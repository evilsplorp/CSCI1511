"""
Program name: Hacker News Top Stories
Author: Raymond Black
Purpose: The purpose of the program is to extract the top 30 stories from Hacker News and display their titles,
         discussion links, and number of comments. Once accepted, the data should be displayed in a bar chart.
         The program makes use of the Hacker News API to retrieve the data and sorts the stories based on the
         number of comments in descending order.
Resources: 1) Starter code was obtained from Python Crash Course, 3rd Edition, Chapter 17, "Data Visualization"
            section, specifically the "hn_submissions.py" example.
           2) Performed Google search to find plotly and went with plotly.express as it was easier to use than
            plotly.graph_objects.
           3) Looked at the plotly express documentation to handle the bar chart appearance, including:
                https://plotly.com/javascript/hover-text-and-formatting/
                https://plotly.com/python/creating-and-updating-figures/
                https://plotly.com/python/axes/

Date: 2026-12-02
"""

from operator import itemgetter
import textwrap
import requests

import plotly.express as px

url = "https://hacker-news.firebaseio.com/v0/topstories.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")

submission_ids = r.json()
submission_dicts = []

for submission_id in submission_ids[:30]:
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()

    submission_dict = {
        "title": response_dict["title"],
        "hn_link": f"https://news.ycombinator.com/item?id={submission_id}",
        "comments": response_dict.get("descendants", 0),
    }
    submission_dicts.append(submission_dict)

submission_dicts = sorted(submission_dicts, key=itemgetter("comments"), reverse=True)

titles = []
links = []
comments = []

for submission_dict in submission_dicts:
    print(f"\nTitle: {submission_dict['title']}")
    print(f"Discussion link: {submission_dict['hn_link']}")
    print(f"Comments: {submission_dict['comments']}")

    title = submission_dict["title"]
    hn_link = submission_dict["hn_link"]

    wrapped_title = "<br>".join(textwrap.wrap(title, width=25))

    titles.append(title)
    links.append(f'<a href="{hn_link}">{wrapped_title}</a>')
    comments.append(submission_dict["comments"])
    hover_texts = titles

title = "Top 30 Hacker News Stories by Comment Count"
labels = {"x": "Article Titles", "y": "Number of Comments"}
fig = px.bar(
    x=links,
    y=comments,
    title=title,
    labels=labels,
    hover_name=hover_texts,
)

fig.update_layout(
    width=2900,
    height=1800,
    title_font_size=28,
    xaxis_title_font_size=20,
    yaxis_title_font_size=20,
    xaxis=dict(
        type="category",
        tickangle=-45,
        tickfont=dict(size=13),
    ),
)
fig.update_traces(
    marker_color="purple",
    marker_line_color="black",
    marker_line_width=1.5,
    opacity=0.6,
    hovertemplate="<b>%{hovertext}</b><br><br>Comments: %{y}<extra></extra>",
)

fig.show()
