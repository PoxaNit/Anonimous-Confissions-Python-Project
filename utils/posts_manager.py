import sqlite3
import json

def getPosts ():

    con   = sqlite3.connect("database/database.db")
    cur   = con.cursor()
    cur.execute("SELECT * from posts")

    posts = cur.fetchall()
    con.close()

    return posts



def insertPost (request):

    postTitle   = request.get_json().get("title")
    postContent = request.get_json().get("content")

    con = sqlite3.connect("database/database.db")
    cur = con.cursor()
    cur.execute(f"""

        INSERT INTO posts (title, content)

        VALUES ("{postTitle}", "{postContent}");

    """)

    con.commit()
    con.close()


    return getPosts()


def posts_manager (request):

    if (request.method == "GET"):

        response = getPosts()

        data = {
          "posts": response
        }

        return json.dumps({
          "message": "OK",
          "succes" : True,
          "data"   : data
        })

    elif (request.method == "POST"):

        response = insertPost(request)

        data = {
          "posts": response
        }

        return json.dumps({
          "message": "Posted",
          "success": True,
          "data"   : data
        })
