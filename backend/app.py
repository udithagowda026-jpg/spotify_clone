from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

def search_song(query):
    ydl_opts = {
        'format': 'bestaudio',
        'noplaylist': True,
        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{query}", download=False)
        if 'entries' in info:
            video = info['entries'][0]
            return {
                "title": video['title'],
                "url": video['url']
            }
    return None

@app.route('/search')
def search():
    query = request.args.get('q')
    result = search_song(query)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)