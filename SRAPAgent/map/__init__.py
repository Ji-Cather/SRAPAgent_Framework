import os
from .baidumap import Baidumap


baidumap=Baidumap(api_key=os.getenv("BAIDU_API_KEY", ""))
