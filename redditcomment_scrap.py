import praw
import pandas as pd

# Authenticate with Reddit
reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="F1SentimentScraper"
)

# Replace with the URL of the race discussion thread (example: Singapore GP 2024)
url = "https://www.reddit.com/r/formula1/comments/1fmrcyj/2024_singapore_gp_race_discussion/"

# Load the submission
submission = reddit.submission(url=url)

# Expand all "More comments"
submission.comments.replace_more(limit=None)

# Extract all comments
comments = []
for comment in submission.comments.list():
    comments.append([comment.body, comment.score, comment.created_utc])

# Save to CSV
df = pd.DataFrame(comments, columns=["comment", "score", "timestamp"])
df.to_csv("singapore_gp_2024_comments.csv", index=False)

print(f"Saved {len(df)} comments from {url}")

# Replace with the URL of the race discussion thread (example: Canadaian GP 2025)
url = "https://www.reddit.com/r/formula1/comments/1lc6mgo/2025_canadian_grand_prix_race_discussion/"

# Load the submission
submissionc = reddit.submission(url=url)

# Expand all "More comments"
submissionc.comments.replace_more(limit=None)

# Extract all comments
commentsc = []
for comment in submissionc.commentsc.list():
    commentsc.append([comment.body, comment.score, comment.created_utc])

# Save to CSV
df = pd.DataFrame(commentsc, columns=["comment", "score", "timestamp"])
df.to_csv("canadian_gp_2025_comments.csv", index=False)

print(f"Saved {len(df)} comments from {url}")
