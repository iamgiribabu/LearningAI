import requests
print("hello wortld")

response = requests.get("https://api.github.com")
print(response.status_code)

# PEP 8 -> Python Enhancement proposal 8

nums = [1,2,3,4,5,6,7,8]

print(nums[-1])