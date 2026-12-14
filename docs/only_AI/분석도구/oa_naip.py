# 애빌린 부지 USDA NAIP 2022 항공사진(퍼블릭 도메인)을 s2_before 와 같은 범위로 받아 web/assets/img/oa_naip2022.jpg 를 만드는 스크립트 (Planetary Computer, rasterio 필요). assets 폴더는 git 에 안 들어가므로 다시 만들 때 씀.
import json, urllib.request, numpy as np, rasterio
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling
from rasterio.transform import from_bounds
from PIL import Image
B = (-99.816, 32.476, -99.758, 32.519); W, H = 2192, 1924
tok = json.load(urllib.request.urlopen("https://planetarycomputer.microsoft.com/api/sas/v1/token/naip", timeout=60))["token"]
urls = ["https://naipeuwest.blob.core.windows.net/naip/v002/tx/2022/tx_060cm_2022/32099/m_3209934_ne_14_060_20220726.tif",
        "https://naipeuwest.blob.core.windows.net/naip/v002/tx/2022/tx_060cm_2022/32099/m_3209926_se_14_060_20220726.tif",
        "https://naipeuwest.blob.core.windows.net/naip/v002/tx/2022/tx_060cm_2022/32099/m_3209934_nw_14_060_20220726.tif",
        "https://naipeuwest.blob.core.windows.net/naip/v002/tx/2022/tx_060cm_2022/32099/m_3209926_sw_14_060_20220726.tif"]
out = np.zeros((3, H, W), np.float32); cnt = np.zeros((H, W), np.float32)
tr = from_bounds(*B, W, H)
for u in urls:
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif"):
        with rasterio.open(f"/vsicurl/{u}?{tok}") as src:
            with WarpedVRT(src, crs="EPSG:4326", transform=tr, width=W, height=H, resampling=Resampling.bilinear) as v:
                a = v.read([1, 2, 3], out_dtype="float32"); m = (a.sum(0) > 0) & (cnt == 0)
                out[:, m] += a[:, m]; cnt[m] += 1
                print(u.rsplit('/', 1)[1], m.mean())
img = (out / np.maximum(cnt, 1)).transpose(1, 2, 0).clip(0, 255).astype(np.uint8)
Image.fromarray(img).save("naip/naip2022_abilene.png"); print("ok", img.shape)
