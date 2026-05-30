import pygame

class NovelleManager:
    def __init__(self):
        self.intro_scenes = [
            {"speaker": "ひち", "text": "OMG、宇宙人があたしの友達、魔法少女を誘拐しました！！"},
            {"speaker": "ひち", "text": "モリちゃんにまた会いたいから、モリちゃんを救わなきゃ！"},
            {"speaker": "ひち", "text": "宇宙人の魔の手からモリちゃんを救い出さなきゃ！！!"},
            {"speaker": "システム", "text": "8つのレベルをクリアして、モリちゃんを救出しよう。"}
        ]
        self.ending_scenes = [
            {"speaker": "ひち", "text": "あああ、モリちゃんですね？！ 大丈夫ですか？？"},
            {"speaker": "モリ", "text": "ええ、そうです！！ひちちゃん、 助けてくれてありがとうございます。。。"},
            {"speaker": "モリ", "text":"でも…ここでも大丈夫でしたよ。宇宙人は私の友達ですよ^^ ごめんなさい！！"},
            {"speaker": "ひち", "text":"ひゃあああ、本当に？？ 😢😢つまり、宇宙人を全員倒す必要はなかったってことですか？"},
            {"speaker": "ひち", "text":"しかも、ここまで飛んでますか。なるほど、そういうことか。。。"},
            {"speaker": "モリ","text": "ふふ、ごめんなさい！！"}
        ]
        self.current_scene_list = self.intro_scenes
        self.current_line = 0

    def start_intro(self):
        self.current_scene_list = self.intro_scenes
        self.current_line = 0

    def start_ending(self):
        self.current_scene_list = self.ending_scenes
        self.current_line = 0

    def get_current(self):
        return self.current_scene_list[self.current_line]

    def next_line(self):
        if self.current_line < len(self.current_scene_list) - 1:
            self.current_line += 1
            return True
        return False