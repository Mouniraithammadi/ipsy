from google.cloud import bigquery

key_path = "ipsy.json"
client = bigquery.Client.from_service_account_json(key_path)


class IDS:
    users = "balmy-renderer-380823.strela.ipsy_users"
    reviews = "balmy-renderer-380823.strela.ipsy_reviews"
    products = "balmy-renderer-380823.strela.ipsy_products"


def query(q):
    query_job = client.query(q)
    try:
        query_job.result()
    except:
        query_job = "error"

    return query_job


def getProductIds():
    q = "select  `product_id` from `" + IDS.products + "` "
    data = query(q)
    ids = []
    ids = [d[0] for d in data]
    return ids


def getUsersIds():
    q = "select  `user_id` from `" + IDS.users + "` "
    data = query(q)
    ids = [d[0] for d in data]
    return ids

def insertUser(data):
    qr = lambda \
        data: "INSERT INTO `balmy-renderer-380823.strela.ipsy_users` (user_id,name , hair, eyes, skin,img_src, join_date) VALUES ('{}', '{}', '{}', '{}' , '{}', '{}' , '{}')".format(
        data["user_id"], data["name"], data["hair"], data["eyes"], data["skin"], data["img_src"], data["join_date"])

    return client.query(qr(data))


q = """CREATE TABLE `balmy-renderer-380823.strela.ipsy_users` (
  `id` INT64 NOT NULL GENERATED ALWAYS AS IDENTITY,
  `user_id` STRING NOT NULL,
  `name` STRING,
  `hair` STRING,
  `eyes` STRING,
  `skin` STRING,
  `img_src` STRING,
  `join_date` STRING,
  PRIMARY KEY (`id`),
  UNIQUE (`user_id`)
);
"""
# print(client.query(q))
# d = getProductIds()
# query("DROP TABLE `balmy-renderer-380823.strela.ipsy_users`")
# print(client.query(f"select * from {IDS.users} ;" ))
# for i in d :
#     print(i)
