# 16--02-2026[Monday]
# Flet and Pygame MP3 Player
# TotallyIndecisive

import os # for file path operations and directory checks
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide" # suppresses the Pygame support prompt that appears when importing pygame

import pygame # for music playback functionality
import flet as ft # for building the user interface (UI) of the MP3 player

"""Pygame music functions code."""

def init_mixer():
    if not pygame.mixer.get_init(): # checks if the mixer module is already initialised to avoid redundant initialisation
        try: # attempts to initialise the mixer module, which is necessary for audio playback. If it fails, it catches the exception and prints an error message.
            pygame.mixer.init() # initialises the mixer module, which is necessary for audio playback. This sets up the audio system and prepares it for playing music.
        except pygame.error as e: # if the mixer module fails to initialise, it catches the exception and prints an error message.
            print("Failed to initialize mixer!", e)
            print("Audio initialisation failed!", e)


def play_music(folder, song_name): # takes the folder path and song name as arguments
    file_path = os.path.join(folder, song_name) # constructs the full file path by joining the folder path and song name. This ensures that the correct file is accessed for playback.

    if not os.path.exists(file_path): # checks if the specified file path exists.
        print("File not found!") # error message is printed if the file does not exist, and the function returns early to prevent further execution.
        return # if the file does not exist, the function exits early to prevent further execution and potential errors.

    pygame.mixer.music.load(file_path)   # loads the specified music file into the mixer for playback. This prepares the audio file to be played when the play function is called.
    pygame.mixer.music.play()            # starts playing the loaded music file. This initiates the audio playback.


def pause_music(): # pause function.
    pygame.mixer.music.pause() # pauses the currently playing music. 


def resume_music(): # resume function.
    pygame.mixer.music.unpause() # resumes the paused music, allowing it to continue playing from where it was paused.


def stop_music(): # stop function.
    pygame.mixer.music.stop() # stops the currently playing music, halting playback and resetting the position to the beginning of the track.


""""Flet User Interface(UI) code"""

def main(page: ft.Page): # main function that sets up the Flet user interface.
    page.title = "Basic MP3 Player" # title for the application window.
    page.theme_mode = ft.ThemeMode.SYSTEM  # sets the theme mode to system's current theme mode.
    page.window_width = 500 # sets the width of the application window to 500 pixels.
    page.window_height = 400 # sets the height of the application window to 400 pixels. 

    init_mixer() # Initialise the mixer before any music operations

# checks if the specified folder ("music") exists. If it does not exist, it adds a message to the page 
# indicating that the folder does not exist and returns early to prevent further execution.
    folder = "music" 
    if not os.path.isdir(folder): 
        page.add(ft.Text(f"Folder does not exist: {folder}", color="red")) # adds a text element to the page with a message indicating that the specified folder does not exist, and the text is colored red to highlight the error.
        return

    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")] # creates a list of all .mp3 files in the specified folder. 

 # checks if the list of mp3 files is empty. If it is, it adds a message to the page indicating that 
 # no .mp3 files were found in the specified folder and returns early to prevent further execution.
    if not mp3_files:
        page.add(ft.Text("No .mp3 files located.", color="red")) # adds a text element to the page with a message indicating that no .mp3 files were found in the specified folder, and the text is colored red to highlight the error.
        return

    # UI elements
    status_text = ft.Text("Select a song to play") # initial status message prompting the user to select a song to play.
    current_song_text = ft.Text("Now Playing: -") # displays the currently playing song, initially set to a placeholder value ("-") until a song is selected and played.

    # List of songs
    song_list = ft.ListView(
        expand=1, # allows the ListView to expand and fill the available space in the layout, ensuring that it takes up as much vertical space as possible within its container.
        spacing=5, # spacing between items in the ListView
        padding=10, # padding around each item in the ListView
        auto_scroll=False, # prevents the ListView from automatically scrolling to the bottom when new items are added.
    )

    # Fill the ListView with buttons (one per song) [web:16][web:13]
    def create_song_button(song_name): # creates a button for each song in the list of mp3 files.
        def on_click(e):
            play_music(folder, song_name) # plays the selected song when the corresponding button is clicked.
            current_song_text.value = f"Now Playing: [{song_name}]" # updates the current song text to display the name of the currently playing song.
            status_text.value = "Status: Playing" # updates the status text to indicate that music is currently playing.
            page.update() # updates the page to reflect the changes in the current song and status after a song is selected and played.

        return ft.ElevatedButton(
            f"{song_name}", # displays the song name on the button
            on_click=on_click, # binds the click event to the on_click function
        )
    
    # for each song in the list of mp3 files, create a button with the song name as its label
    #  and add it to the song_list ListView. This allows users to click on a song button to play the corresponding song.
    for song in mp3_files: 
        song_list.controls.append(create_song_button(song))

    # Playback control buttons
    def on_pause(e): # pause function for the pause button.
        pause_music() # pauses the music playback when the pause button is clicked.
        status_text.value = "Status: PAUSED." # informs the user that the music has been paused
        page.update() # updates the page to reflect the new status after pausing the music.

    def on_resume(e): # resume function for the resume button.
        resume_music() # resumes the music playback when the resume button is clicked.
        status_text.value = "Status: RESUMED." # informs the user that the music has been resumed
        page.update() # updates the page to reflect the new status after resuming the music.

    def on_stop(e): # stop function for the stop button.
        stop_music() # stops the music playback when the stop button is clicked.
        status_text.value = "Status: STOPPED." # informs the user that the music has been stopped
        page.update() # updates the page to reflect the new status after stopping the music.
 
 # creates a row of control buttons (PAUSE, RESUME, STOP) that allow the user to control the music playback. 
 # Each button is linked to its respective function (on_pause, on_resume, on_stop) that handles the corresponding action when the button is clicked.
    controls_row = ft.Row(
        controls=[
            ft.ElevatedButton("PAUSE", on_click=on_pause),
            ft.ElevatedButton("RESUME", on_click=on_resume), # 
            ft.ElevatedButton("STOP", on_click=on_stop), 
        ],
        alignment=ft.MainAxisAlignment.CENTER, # centers the control buttons horizontally within the row.
    )

    # Layout
    page.add(
        ft.Column(
           
            controls=[
                ft.Text("***MP3 PLAYER***", size=25, weight=ft.FontWeight.BOLD, color="blue"), # title text for the MP3 player.
                ft.Text("Song List:"), # label for the song list section of the UI.
                song_list, # the ListView that contains the buttons for each song, allowing users to select and play songs from the list.
                current_song_text, # displays the currently playing song, updating dynamically when a song is selected and played.
                status_text, # displays the current status of the music playback, providing feedback to the user about the state of the music player.
                controls_row, # the row of control buttons that allow the user to control the music playback, providing interactive functionality to the MP3 player.
            ],
            expand=True, # makes the column take up all available vertical space, allowing for better centering of content
        )
    )


if __name__ == "__main__":   
    ft.app(target=main)