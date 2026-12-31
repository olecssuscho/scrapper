from fastapi import APIRouter
from schemas.urls import UrlsSCHEMAS
from services.scrapper import find_in_all_page_title_price

router = APIRouter(prefix="/scr",tags=["Scrapping"])

@router.post("/list")
def get_name_price_for_list(url: UrlsSCHEMAS):
    return find_in_all_page_title_price(url.url._url)