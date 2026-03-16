import streamlit as st
import random

st.title("👻 Tiny Horror Story Generator (Offline Version)")
user_input = st.text_input("Enter a setting, object, or character:")

stories = [
    "The {item} sat quietly in the corner of the dark room, but when I blinked, it was closer. I heard a soft whisper, my name, though I was alone. Something about its eyes made me freeze in terror.",
    "I found the {item} in the attic, dusty and forgotten. That night, I woke to the sound of footsteps and soft laughter echoing through the house. The {item} wasn’t where I left it, and I knew it had moved on its own.",
    "No one told me the {item} had a mind of its own. Every night, I would hear it shifting, whispering, and staring. Then I realized, the more I tried to ignore it, the closer it crept into my dreams.",
    "The {item} was just a toy—or so I thought. But in the middle of the night, I woke to it sitting upright, staring at me with an expression I couldn’t describe. I tried to scream, but my voice froze in my throat.",
    "I carried the {item} home, thinking it harmless. By midnight, shadows moved oddly in my room, and faint giggles echoed around me. The {item} whispered secrets I never wanted to know, and I couldn’t get rid of it.",
    "The {item} appeared in my room when I was alone, but nobody else saw it. Each night it grew bolder, tapping on the windows and whispering my fears. I realized too late that it was learning from me, feeding off my panic.",
    "I thought I bought a simple {item} at a yard sale. That evening, lights flickered, doors creaked, and I felt watched. By morning, the {item} had moved closer to my bed, its presence undeniable and suffocating."
]
if st.button("Generate Horror Story") and user_input.strip():
    story_template = random.choice(stories)
    story = story_template.format(item=user_input)
    st.subheader("Your Tiny Horror Story")
    st.write(story)