import yt_dlp
import os
#======================
#Primera versión
#======================
#url = input("Ingrese su url: ")
#
#ydl_opts = {
#    'outtmpl': '%(title)s.%(ext)s',
#}
#
#try:
#    with yt_dlp.YoutubeDL(ydl_opts) as ydl: 
#        ydl.download([url])  
#    print("Descarga completa")
#
#except Exception as e:
#    print(f"Error: {e}")

def downloader_yt():
    #Petición de url 
    url = input("Ingrese URL: ").strip()
    
    #Verificación de directorio
    downloads_dir = "Downloads"
    if not os.path.exists(downloads_dir):
        os.makedirs(downloads_dir)
    
    #Formato de descarga video
    ydl_opts = {
        'outtmpl': f'{downloads_dir}/%(title)s.%(ext)s',
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        #En caso de ser una playlist solo descarga la del link que mandas
        'noplaylist': True, 
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("Descarga completa")

    except Exception as e:
        print(f"❌ Error: {e}")

downloader_yt()