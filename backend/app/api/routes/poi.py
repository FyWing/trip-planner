"""POI相关API路由"""

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from ...config import get_settings
from ...planner.amap import AmapPlannerClient
from ...services.amap_service import get_amap_service
from ...services.unsplash_service import get_unsplash_service

router = APIRouter(prefix="/poi", tags=["POI"])
SEARCH_SOURCE_ROLES = {"food", "scenic", "hotel"}


class POIDetailResponse(BaseModel):
    """POI详情响应"""
    success: bool
    message: str
    data: Optional[dict] = None


@router.get(
    "/detail/{poi_id}",
    response_model=POIDetailResponse,
    summary="获取POI详情",
    description="根据POI ID获取详细信息,包括图片"
)
async def get_poi_detail(poi_id: str):
    """
    获取POI详情

    Args:
        poi_id: POI ID

    Returns:
        POI详情响应
    """
    try:
        amap_service = get_amap_service()

        # 调用高德地图POI详情API
        result = amap_service.get_poi_detail(poi_id)

        return POIDetailResponse(
            success=True,
            message="获取POI详情成功",
            data=result
        )

    except Exception as e:
        print(f"❌ 获取POI详情失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"获取POI详情失败: {str(e)}"
        )


@router.get(
    "/search",
    summary="搜索POI",
    description="根据关键词搜索POI"
)
async def search_poi(
    keywords: str,
    city: str = "北京",
    source_role: str = Query(default="food", description="POI类型: food/scenic/hotel")
):
    """
    搜索POI

    Args:
        keywords: 搜索关键词
        city: 城市名称

    Returns:
        搜索结果
    """
    try:
        role = source_role if source_role in SEARCH_SOURCE_ROLES else "food"
        settings = get_settings()
        amap_key = settings.amap_api_key
        if not amap_key:
            raise ValueError("高德地图API Key未配置")

        amap_client = AmapPlannerClient(amap_key)
        result = amap_client.search_keywords(
            city=city,
            keywords=[keywords],
            source_role=role,
            limit=5,
            require_location=True,
            source_bucket="frontend_search",
        )

        return {
            "success": True,
            "message": "搜索成功",
            "data": result
        }

    except Exception as e:
        print(f"❌ 搜索POI失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"搜索POI失败: {str(e)}"
        )


def _first_photo_url(photos: object) -> Optional[str]:
    if not isinstance(photos, list):
        return None
    for photo in photos:
        if isinstance(photo, dict):
            url = photo.get("url")
            if isinstance(url, str) and url:
                return url
        elif isinstance(photo, str) and photo:
            return photo
    return None


def _normalize_attraction_name(value: str) -> str:
    removable_chars = " \t\r\n·.,，。:：;；()（）[]【】《》<>「」『』-—_/\\|"
    return "".join(char for char in value if char not in removable_chars).lower()


def _is_same_attraction(target_name: str, poi_name: str) -> bool:
    target = _normalize_attraction_name(target_name)
    poi = _normalize_attraction_name(poi_name)
    if not target or not poi:
        return False
    if target == poi:
        return True

    shorter, longer = sorted((target, poi), key=len)
    return len(shorter) >= 4 and shorter in longer and len(shorter) / len(longer) >= 0.6


def _get_amap_photo_url(name: str, city: Optional[str], amap_key: str) -> Optional[str]:
    try:
        amap_client = AmapPlannerClient(amap_key)
        raw = amap_client.get(
            "/place/text",
            {
                "keywords": name,
                "city": city or "",
                "citylimit": "true" if city else "false",
                "extensions": "all",
                "offset": 5,
                "page": 1,
            },
        )
    except Exception as exc:
        print(f"⚠️ 高德图片查询失败: {name}: {exc}")
        return None

    for poi in raw.get("pois", []):
        if not isinstance(poi, dict):
            continue
        poi_name = poi.get("name")
        if not isinstance(poi_name, str) or not _is_same_attraction(name, poi_name):
            continue
        photo_url = _first_photo_url(poi.get("photos"))
        if photo_url:
            return photo_url
    return None


@router.get(
    "/photo",
    summary="获取景点图片",
    description="根据景点名称获取图片，优先使用高德POI图片，失败后使用Unsplash"
)
async def get_attraction_photo(name: str, city: Optional[str] = Query(default=None)):
    """
    获取景点图片

    Args:
        name: 景点名称

    Returns:
        图片URL
    """
    try:
        settings = get_settings()
        photo_url = None
        source = "none"

        if settings.amap_api_key:
            photo_url = _get_amap_photo_url(name, city, settings.amap_api_key)
            if photo_url:
                source = "amap"

        if not photo_url:
            unsplash_service = get_unsplash_service()
            query_prefix = f"{name} {city}" if city else name
            photo_url = unsplash_service.get_photo_url(f"{query_prefix} China landmark")

        if not photo_url:
            # 如果没找到,尝试只用景点名称搜索
            photo_url = unsplash_service.get_photo_url(name)
        if photo_url and source == "none":
            source = "unsplash"

        return {
            "success": True,
            "message": "获取图片成功",
            "data": {
                "name": name,
                "photo_url": photo_url,
                "source": source,
            }
        }

    except Exception as e:
        print(f"❌ 获取景点图片失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"获取景点图片失败: {str(e)}"
        )
