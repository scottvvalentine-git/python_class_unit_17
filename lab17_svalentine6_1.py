"""
    Program: Refactor api pulls
    Programmer: Scott Valentine
    Intended Outcome: alter code to try and catch errors
    Original Question:  1.	Refactor code in ‘hn_submissions.py’:
                        The in-chapter code, Chapter 17, using Hacker News, ‘hn_submissions.py’, returns a list of the most popular articles. 
                        When running the script, an exception occurs:
                        File “hn_submissions.py", line 24, in <module>
                            'comments': response_dict['descendants'],
                        KeyError: 'descendants'
                    Test the code to observe if you get the same results. Now, whether you get the same error or get a success,
                    it would be important to look for code segments which need to capture these exceptions and avoid a Traceback.
                    Refactor the script to avoid terminating because of a KeyError. 

"""
from operator import itemgetter
import requests

# Make an API call and check the response.
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status code: {r.status_code}")

# Process information about each submission.
submission_ids = r.json()

submission_dicts = []
for submission_id in submission_ids[:15]:
    # Make a new API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()
    
    # Build a dictionary for each article.
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': response_dict.get('descendants',None),
    }
    submission_dicts.append(submission_dict)

submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),
                            reverse=True)

for submission_dict in submission_dicts:
    print(f"\nTitle: {submission_dict.get('title','Unknown')}")
    print(f"Discussion link: {submission_dict.get('hn_link','No Link')}")
    print(f"Comments: {submission_dict.get('comments','No Comments')}")