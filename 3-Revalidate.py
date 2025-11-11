# import requests
# import json

# url = "https://meetingpointappfuncs.azurewebsites.net/api/Revalidate_cache"

# payload = json.dumps({
#   "secret": "Cw_Revalidate_Cache",
#   "path": "/detecht/*",
#   "tag": "product-Kesimpta's competitors"
# })
# headers = {
#   'Content-Type': 'application/json'
# }

# response = requests.request("POST", url, headers=headers, data=payload)

# print(response.text)


#LO DEJO EN DESUSO, LO REEMPLACE POR 3-post_detecht_request.py