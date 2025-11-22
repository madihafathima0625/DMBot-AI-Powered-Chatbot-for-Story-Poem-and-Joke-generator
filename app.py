from flask import Flask, render_template, request, jsonify 
import random

app = Flask(__name__)

# Themed stories
stories = {
     "comedy": (
        "Jimmy had always wanted a talking parrot. So when he found a pet store selling one at half price, he couldn’t resist. "
        "“Why is it so cheap?” he asked. The store owner hesitated. “Well… it has a bit of a mouth on it.”\n\n"
        "Jimmy laughed. “I can handle that.”\n\n"
        "He took the parrot home and named it Charlie. At first, Charlie was charming. He greeted guests, whistled tunes, and even cracked jokes. "
        "But then, his true personality came out.\n\n"
        "One morning, Jimmy walked past the cage, and Charlie shouted, “Hey, wake up, lazy human! You look terrible.”\n\n"
        "Jimmy frowned. “That’s rude.”\n\n"
        "Charlie shrugged. “Just being honest.”\n\n"
        "Over time, things got worse. Charlie started mocking Jimmy’s love life. When Jimmy’s date came over, Charlie blurted, “Oh, another one? "
        "You’re not great at keeping them, huh?”\n\n"
        "Embarrassed, Jimmy decided to teach Charlie a lesson. He covered the cage with a cloth, hoping silence would humble the bird. "
        "But Charlie kept talking. “Oh, it’s dark! Are we in a horror movie?”\n\n"
        "Jimmy groaned.\n\n"
        "Finally, he called the pet store. “How do I make my parrot behave?”\n\n"
        "The owner laughed. “Put him in the freezer for a minute.”\n\n"
        "Hesitant but desperate, Jimmy placed Charlie inside for 30 seconds.\n\n"
        "Silence.\n\n"
        "Worried, he pulled the bird out. Charlie shivered, fluffed his feathers, and said, “I sincerely apologize. I’ll be a perfect gentleman from now on.”\n\n"
        "Jimmy blinked. “Wow, that worked!”\n\n"
        "Charlie gulped. “Yeah. By the way… what did the chicken do?”\n\n"
        "Jimmy burst out laughing."
    ),
    
    "horror": (
        "Sarah moved into a quaint old house at the edge of town. It had charm—antique furniture, creaky floors, and a massive mirror in the hallway.\n\n"
        "One night, as she brushed her hair, she noticed something strange. Her reflection was slower than her.\n\n"
        "She raised her hand, but the mirror-self took a full second to respond.\n\n"
        "She laughed nervously. “I must be imagining things.”\n\n"
        "But it got worse. The next night, her reflection smiled when she wasn’t smiling.\n\n"
        "Fear gripped her, but she convinced herself it was stress.\n\n"
        "Then, one evening, while watching TV, a noise came from the hallway. A soft whisper.\n\n"
        "She turned and gasped—her reflection was stepping out of the mirror.\n\n"
        "Frozen in terror, Sarah watched as the mirror version smiled. “You’ve been staring at me for too long,” it said. “It’s my turn now.”\n\n"
        "The figure reached for her, and everything went black.\n\n"
        "The next morning, Sarah walked past the mirror, smiling. But if you looked closely, the real Sarah… was now inside the glass, banging silently."
    ),

    "sci-fi": """The Last Signal

In the year 3025, humanity had left Earth, seeking new worlds.  
Captain Orion received a distress signal from a derelict spaceship floating in the void.  
As he boarded, he realized the ship wasn’t abandoned—something was watching him.  
Something… *not human*.
    """,
     "thriller": (
        "David worked the night shift as a taxi driver. One rainy night, he picked up a woman at the edge of the city. She wore an old-fashioned dress and held a small purse.\n\n"
        "“Where to?” he asked.\n\n"
        "“Maplewood Cemetery.”\n\n"
        "David glanced at her in the mirror. “That’s… a cemetery.”\n\n"
        "“Yes,” she whispered.\n\n"
        "The ride was quiet. Something about her felt off. When he pulled up to the cemetery, she smiled. “Thank you.” She handed him a gold coin and stepped out.\n\n"
        "David turned back—but she had vanished.\n\n"
        "His hands shook as he looked at the coin. It was dated 1890.\n\n"
        "He floored the gas, never looking back."
    ),

}

# Themed poems
poems= {
            "happy": """A Day of Joy

The sun wakes up with a golden grin,
Birds chirp loud as a new day begins.
Laughter dances on the breeze,
Happiness hums in the swaying trees.

A hug, a smile, a friendly cheer,
Sprinkles of joy make life so dear.
So laugh, be kind, and let love grow,
Life’s a party—enjoy the show! 
            """,
            "comedy": """The Misadventure of Mr. Bean 

Mr. Bean went out to bake a cake,
But used salt instead—what a big mistake!
He mixed and stirred, he rolled and spun,
Then took a bite… and had to run!

His dog just sniffed and walked away,
The cat hissed loud—"Not today!"
So next time, Bean, don’t rush or race,
Check the labels—just in case!
            """,
            "horror": """Whispers in the Dark 
            
A creak… a crack… the floorboards groan,
A shadow moves when you're alone.
A whisper slithers near your ear,
"Don’t turn around… I’m standing here."

You hold your breath, you dare not peek,
Something laughs—its voice is weak.
You bolt, you run, you lock the door,
But the whispers say… There’s room for more.
            """
 }

# Jokes list
jokes = [
    "Why was the math book sad? It had too many problems.",
    "Why don’t eggs tell jokes? They might crack up!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "Why don’t skeletons fight each other? They don’t have the guts.",
]

# Function to generate a story, poem, or joke
def generate_content(content_type, theme=None):
    if content_type == 'story':
        return stories.get(theme, random.choice(list(stories.values())))  # Pick random story if no theme
    
    elif content_type == 'poem':
        return poems.get(theme, random.choice(list(poems.values())))  # Pick random poem if no theme

    elif content_type == 'joke':
        return random.choice(jokes)

    else:
        return "I don't understand that request. Please ask for a story, poem, or joke."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    user_input = request.json['input'].lower()

    if 'story' in user_input:
        theme = None
        if 'comedy' in user_input:
            theme = 'comedy'
        elif 'horror' in user_input:
            theme = 'horror'
        elif 'sci-fi' in user_input or 'science fiction' in user_input:
            theme = 'sci-fi'
        elif 'thriller' in user_input:
            theme = 'thriller'
        
        response = generate_content('story', theme)

    elif 'poem' in user_input:
        theme = None
        if 'happy' in user_input:
            theme = 'happy'
        elif 'comedy' in user_input:
            theme = 'comedy'
        elif 'horror' in user_input:
            theme = 'horror'
        
        response = generate_content('poem', theme)

    elif 'joke' in user_input:
        response = generate_content('joke')

    else:
        response = "Sorry, I can only generate stories, poems, or jokes."

    return jsonify({'message': response})

if __name__ == '__main__':
    app.run(debug=True)

