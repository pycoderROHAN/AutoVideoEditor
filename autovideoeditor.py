from moviepy.editor import *
from gTTS import gTTS
import os

def create_auro_video(text, bg_music_path, output_name):
    print("Audio generate ho raha hai...")
    # 1. Text ko Audio (Speech) mein convert karein
    tts = gTTS(text=text, lang='hi')
    tts.save("spoken_audio.mp3")
    
    # 2. Video ka Duration calculate karein
    audio_clip = AudioFileClip("spoken_audio.mp3")
    duration = audio_clip.duration + 2 # Audio jitna time, utni hi video lambi hogi
    
    print("Video render ho rahi hai...")
    # 3. Plain color ya background image ki video banayein
    video_clip = ColorClip(size=(1280, 720), color=(30, 30, 30), duration=duration)
    
    # 4. Audio ko Video mein add karein
    video_clip = video_clip.set_audio(audio_clip)
    
    # 5. Background Music add karein (optional hai, sound kam rakhein)
    if os.path.exists(bg_music_path):
        bg_music = AudioFileClip(bg_music_path).volumex(0.2)
        # Background music ko audio ke sath mix karein
        final_audio = CompositeAudioClip([audio_clip, bg_music])
        video_clip = video_clip.set_audio(final_audio)
    
    # 6. Final Video File Save Karein
    video_clip.write_videofile(output_name, fps=24, codec='libx264', audio_codec='aac')
    
    # Clean up (temporary files delete karein)
    audio_clip.close()
    os.remove("spoken_audio.mp3")
    print(f"Video taiyaar ho gayi: {output_name}")

# --- Test Karne Ke Liye ---
if __name__ == "__main__":
    script_text = "Namaste! Auro Video Editor mein aapka swagat hai."
    music = "background_music.mp3" # Apni audio file ka naam yahan dalein
    
    create_auro_video(text=script_text, bg_music_path=music, output_name="auro_video.mp4")