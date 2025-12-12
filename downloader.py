import yt_dlp
import os

def my_hook(d):
    if d['status'] == 'downloading':
        try:
            total = d.get('total_bytes') or d.get('total_bytes_estimate')
            downloaded = d.get('downloaded_bytes', 0)
            if total:
                porcentage = downloaded / total
            else:
                porcentage = 0
        except:
            porcentage = 0

        info = d.get('info_dict', {})
        title = info.get('title', 'Unknown Title')

        index = info.get('playlist_index')
        total_videos  = info.get('n_entries')

        if index and total_videos:
            message = f"Video {index} de {total_videos}: {title}"
        else:
            message = f"Descargando: {title}"

        if callback_progress:
            callback_progress(porcentage, message)

    

callaback_progress = None

def download_audio(url_playlist, detine_route, function_progress):
    global callback_progress
    callback_progress = function_progress

    current_directory = os.getcwd()
    ffmpeg_route = os.path.join(current_directory, 'bin')

    print ("Buscando FFmepg en: " + ffmpeg_route)

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(detine_route, '%(title)s.%(ext)s'),
        'ffmpeg_location': ffmpeg_route,
        'ignoreerrors': True,
        'noplaylist': False,
        'progress_hooks': [my_hook],
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        },
        {
            'key': 'FFmpegMetadata',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Iniciando descarga de: {url_playlist}")
            ydl.download([url_playlist])
            print("Descarga completada.")
    except Exception as e:
        print(f"Ocurrió un error durante la descarga: {e}")