import set_users_info
# print(getUserInfo())
data = set_users_info.getUserName("p-ldp17n3fczv3206x")
users = data.get("data")
for user in users:
    print("user id     >>>>>>    " + str(user["userId"]))
    print("userName     >>>>>>    " + str(user["userName"]))
    print("userName     >>>>>>    " + str(user["userName"]))
print(len(users))




""""
comment
dateCreated
dbUserName
productBrand
productDescription
productId
productImage
productName
productRating
userId
userImage
userName
"""
