import requests

def fetch_user(username):
    url = "https://leetcode.com/graphql"

    query = {
        "query": """
        query getUserProfile($username: String!) {
          matchedUser(username: $username) {
            submitStats {
              acSubmissionNum {
                difficulty
                count
              }
            }
          }
        }
        """,
        "variables": {"username": username}
    }

    r = requests.post(url, json=query)
    return r.json()
