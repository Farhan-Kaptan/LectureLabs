def youtube_id(url):
    url = url.strip()
    for marker in ["watch?v=", "youtu.be/", "/shorts/"]:
        if marker in url:
            video_id = url.split(marker)[1][:11]
            return video_id if len(video_id) == 11 else None
    return None

