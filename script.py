import json

# Load JSON files
with open("followers_1.json", "r", encoding="utf-8") as f:
    followers_data = json.load(f)

with open("following.json", "r", encoding="utf-8") as f:
    following_data = json.load(f)

# Extract usernames

# Followers format
followers = set()
for item in followers_data:
    username = item["string_list_data"][0]["value"]
    followers.add(username)

# Following format
following = set()
for item in following_data["relationships_following"]:
    username = item["string_list_data"][0]["value"]
    following.add(username)

# Comparisons
not_following_back = following - followers
not_followed_back = followers - following
mutuals = followers & following

# Output
print("\n--- RESULTS ---\n")

print(f"People you follow who DON'T follow you back ({len(not_following_back)}):")
for user in sorted(not_following_back):
    print(user)

print("\n------------------------\n")

print(f"People who follow you but you DON'T follow back ({len(not_followed_back)}):")
for user in sorted(not_followed_back):
    print(user)

print("\n------------------------\n")

print(f"Mutual followers ({len(mutuals)}):")
# optional: comment this out if too many
# for user in sorted(mutuals):
#     print(user)