import json

# Load files
with open("followers_1.json", "r", encoding="utf-8") as f:
    followers_data = json.load(f)

with open("following.json", "r", encoding="utf-8") as f:
    following_data = json.load(f)

# --- Extract followers ---
followers = set()

for item in followers_data:
    try:
        username = item["string_list_data"][0]["value"]
        followers.add(username)
    except (KeyError, IndexError):
        continue

# --- Extract following ---
following = set()

for item in following_data.get("relationships_following", []):
    try:
        username = item["title"]  # ✅ THIS is the fix
        following.add(username)
    except KeyError:
        continue

# --- Debug counts ---
print(f"\nFollowers count: {len(followers)}")
print(f"Following count: {len(following)}")

# --- Comparisons ---
not_following_back = following - followers
not_followed_back = followers - following
mutuals = followers & following

# --- Results ---
print("\n--- RESULTS ---\n")

print(f"People you follow who DON'T follow you back ({len(not_following_back)}):")
for user in sorted(not_following_back):
    print(user)

print("\n------------------------\n")

print(f"People who follow you but you DON'T follow back ({len(not_followed_back)}):")
for user in sorted(not_followed_back):
    print(user)

print("\n------------------------\n")
print(f"Mutuals: {len(mutuals)}")