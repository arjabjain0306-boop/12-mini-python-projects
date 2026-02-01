How to Run the Adventure Game (with story.txt)
1️⃣ Install Python

Make sure you have Python 3 installed.

To check, open Command Prompt / Terminal and type:

python --version


If it shows a version like Python 3.11.4, Python is installed.

If not, download it from python.org
 and install it.

During installation, check “Add Python to PATH”.

2️⃣ Prepare Your Project Folder

Create a folder for your game. Example:

AdventureGame/
   ├── adventure_game.py
   └── story.txt


adventure_game.py → Your Python code (the adventure game).

story.txt → A text file that stores or shows the story content. You can write the default story in it:

Today I woke up feeling very happy.
I quickly grabbed my backpack and rushed to college because I was already running late.
...

3️⃣ How Your Game Can Use story.txt

If you want your game to read the story from story.txt and display it:

# Open the story file in read mode
with open("story.txt", "r") as file:
    story = file.read()

print("Here is your story:")
print(story)


If you want the game to save player inputs to story.txt:

player_story = "Today I woke up feeling excited..."

# Save the story
with open("story.txt", "w") as file:
    file.write(player_story)


Make sure story.txt is in the same folder as adventure_game.py or give the full path.

4️⃣ Run the Game

Open Command Prompt / Terminal.

Navigate to the folder where your files are:

cd path_to_your_folder/AdventureGame


Run the game:

python adventure_game.py


Follow the on-screen instructions:

Enter your name.

Choose left or right.

Pick a vehicle (bike, truck, aeroplane).

At the end, if your game reads/writes story.txt, it will display or save the story.

5️⃣ Example Output
Enter your name: Arjab
Hello! Arjab welcome to adventure game

You are going to mountain, there is road come to end. Where do you go? left/right: left
Now you have two options to go ahead: bike or truck? truck
You reached your destination, you win!

Here is your story:
Today I woke up feeling very happy.
I quickly grabbed my backpack and rushed to college because I was already running late.
...
