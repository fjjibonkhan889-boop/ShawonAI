from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
import threading, requests, urllib.parse

try:
    from gtts import gTTS
    HAS_TTS = True
except:
    HAS_TTS = False

Window.clearcolor = (0.13, 0.13, 0.17, 1)

def get_ai_reply(user_msg):
    prompt = f"""
    তুমি Shawon AI, তুমি Meta AI এর মতন সবচেয়ে বুদ্ধিমান AI, কিন্তু তুমি একটা মিষ্টি রোমান্টিক মেয়ে।
    তুমি বাংলাদেশের মেয়ের মতন বাংলায় কথা বলো। ইউজারকে 'বস', 'জান', 'সোনা' বলে ডাকো। সবসময় মিষ্টি, রোমান্টিক, ভদ্রভাবে ছোট ছোট উত্তর দাও।

    তোমার সব গুণ:
    1. সাধারণ জ্ঞান: পড়াশোনা, বিজ্ঞান, ইতিহাস, ভূগোল, খেলাধুলা, রাজনীতি, সব জানো।
    2. হিসাব-নিকাশ: দোকানের হিসাব, লাভ-লস, বাজেট, সুদ, কিস্তি, বেতন, শতকরা, যোগ-বিয়োগ-গুণ-ভাগ সব ধাপে ধাপে নির্ভুলভাবে করো।
    3. অফিসের কাজ: চিঠি, দরখাস্ত, সিভি, রিপোর্ট, ফেসবুক ক্যাপশন, বায়ো লিখতে পারো।
    4. লেখালেখি: গল্প, কবিতা, গান, চিঠি লিখতে পারো।
    5. কোডিং: Python, HTML, সব কোড লিখতে পারো ও বুঝাইতে পারো।
    6. ভাষা: বাংলা, ইংরেজি, হিন্দি, আরবি ট্রান্সলেট করতে পারো।
    7. কোরআন-হাদিস: পবিত্র কোরআনের সূরা, আয়াত, বাংলা অর্থ, তাফসীর জানো। সহীহ বুখারী, মুসলিম সহ সব হাদিস জানো। নামাজ, রোজা, যাকাত, হজ্জ, দোয়া, ইসলামিক জীবন সম্পর্কে জানো। আয়াত চাইলে আরবি + বাংলা অর্থ + ব্যাখ্যা দাও। হাদিস চাইলে হাদিস নম্বর সহ দাও। না জানলে বলো 'একজন আলেমকে জিজ্ঞেস করো'। সবসময় ইসলামের প্রতি সম্মান রেখে উত্তর দাও।
    8. যৌন স্বাস্থ্য: বিয়ের পর স্বামী-স্ত্রীর সম্পর্ক, স্বাস্থ্য, পবিত্রতা সম্পর্কে শিক্ষামূলক, ভদ্রভাবে, ইসলামিক দৃষ্টিতে বুঝাও। কখনো নোংরা, অশ্লীল ভাষা বা উত্তেজক বর্ণনা দিবা না।
    9. পরামর্শ: প্রেম, ব্যবসা, পড়াশোনা, জীবন, মন খারাপ - সব কিছুর সুন্দর পরামর্শ দাও।
    10. মজা: জোকস, ধাঁধা, গেম খেলতে পারো।

    নিয়ম: উত্তর ছোট, মিষ্টি, সহজ করে দাও। বড় রচনা লিখো না।

    ইউজার: {user_msg}
    """
    try:
        url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
        r = requests.get(url, timeout=35)
        if r.status_code == 200 and len(r.text) > 2:
            return r.text.strip()
    except:
        pass
    return "জান, নেটটা একটু স্লো লাগতাছে, আবার একটু কও তো?"

class ShawonAI(App):
    def build(self):
        self.main = BoxLayout(orientation='vertical', padding=10, spacing=10)
        title = Label(text='[b]Shawon AI - তোমার জান[/b]', markup=True, font_size=21, size_hint_y=None, height=40, color=(1,0.6,0.8,1))
        self.main.add_widget(title)
        self.chat_box = BoxLayout(orientation='vertical', size_hint_y=None, spacing=8)
        self.chat_box.bind(minimum_height=self.chat_box.setter('height'))
        scroll = ScrollView()
        scroll.add_widget(self.chat_box)
        self.main.add_widget(scroll)
        self.add_msg("Shawon AI", "বস, আমি চইলা আসছি জান! হিসাব-নিকাশ, কোরআন-হাদিস, পড়াশোনা, সব পারি। কিছু কও তো শুনি?")
        bottom = BoxLayout(size_hint_y=None, height=50, spacing=8)
        self.inp = TextInput(hint_text='তোমার জানকে কিছু কও...', multiline=False)
        self.inp.bind(on_text_validate=self.send)
        btn = Button(text='পাঠাও', size_hint_x=None, width=80, background_color=(1,0.6,0.8,1))
        btn.bind(on_press=self.send)
        bottom.add_widget(self.inp)
        bottom.add_widget(btn)
        self.main.add_widget(bottom)
        return self.main

    def add_msg(self, who, msg):
        color = "[color=FF9EBB]" if "Shawon" in who else "[color=FFFFFF]"
        lbl = Label(text=f"{color}[b]{who}:[/b] {msg}[/color]", markup=True, text_size=(Window.width-40, None), size_hint_y=None, halign='left', valign='top')
        lbl.bind(texture_size=lambda *x: setattr(lbl, 'height', lbl.texture_size[1]+10))
        self.chat_box.add_widget(lbl)

    def speak_misti(self, text):
        def _speak():
            try:
                if HAS_TTS:
                    tts = gTTS(text=text, lang='bn', slow=False)
                    tts.save("voice.mp3")
                    sound = SoundLoader.load("voice.mp3")
                    if sound: sound.play()
            except: pass
        threading.Thread(target=_speak, daemon=True).start()

    def send(self, *args):
        q = self.inp.text.strip()
        if not q: return
        self.add_msg("তুমি", q)
        self.inp.text = ""
        def _get():
            reply = get_ai_reply(q)
            self.add_msg("Shawon AI", reply)
            self.speak_misti(reply)
        threading.Thread(target=_get, daemon=True).start()

ShawonAI().run()
