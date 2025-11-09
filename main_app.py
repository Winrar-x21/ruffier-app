from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from instructions import *
from kivy.uix.textinput import TextInput
from ruffier import test
class ScrButton(Button):
   def __init__(self, screen, direction='left', goal='main', **kwargs):
      super().__init__(**kwargs)
      self.screen = screen
      self.direction = direction
      self.goal = goal

   def on_press(self):
      self.screen.manager.transition.direction = self.direction
      self.screen.manager.current = self.goal

age = -1
puls = -1
puls2 = -1
puls3 = -1

class MainScr(Screen):
   def __init__(self,name):
      super().__init__(name = name)
      v1 = BoxLayout(orientation='vertical',size_hint=(0.5, 0.7),pos_hint={'center_x': 0.5}, spacing = 0)
      h2 = BoxLayout(orientation='horizontal', size_hint=(0.7, 0.1))
      h3 = BoxLayout(orientation='horizontal', size_hint=(0.7, 0.1))
      toby = Label(text= txt_instruction, pos_hint={'center_x': 0.5})
      bgr = Button(size_hint=(0.8,0.1), text="Начать")
      bgr.on_press = self.next
      niga = Label(text='имя:')
      nigga = Label(text='Старость:')
      self.bozo = TextInput()
      hoh = TextInput()
      v1.add_widget(toby)
      h2.add_widget(niga)
      h2.add_widget(hoh)
      h3.add_widget(nigga)
      h3.add_widget(self.bozo)
      v1.add_widget(h2)
      v1.add_widget(h3)
      v1.add_widget(bgr)
      self.add_widget(v1)

   def next(self):
      global age 
      self.manager.transition.direction = 'left'
      self.manager.current = '1'

      age = self.bozo.text
      


class STScreen(Screen):
   def __init__(self,name):
      super().__init__(name = name)
      v1 = BoxLayout(orientation='vertical',size_hint=(0.5, 0.5),pos_hint={'center_x': 0.5, 'center_y': 0.5})
      famusov = BoxLayout(orientation='horizontal', size_hint=(0.7, 0.1))
      noob = Label(text= txt_test1, pos_hint={'center_x': 0.5})
      big = Button(size_hint=(0.8,0.1), text="Продолжить")
      big.on_press = self.next
      bezumni = Label(text='Введите результат:')
      self.svozo = TextInput()
      famusov.add_widget(bezumni)
      famusov.add_widget(self.svozo)
      v1.add_widget(noob)
      v1.add_widget(famusov)
      v1.add_widget(big)
      self.add_widget(v1)


   def next(self):
      global puls 
      self.manager.transition.direction = 'left'
      self.manager.current = '2'

      puls = self.svozo.text

class NDScreen(Screen):
   def __init__(self,name):
      super().__init__(name = name)
      v1 = BoxLayout(orientation='vertical',size_hint=(0.5, 0.5),pos_hint={'center_x': 0.5, 'center_y': 0.5})
      c4 = BoxLayout(orientation='vertical', size_hint=(0.5, 0.2),pos_hint={'center_x': 0.5, 'center_y': 0.1})
      gnil = Label(text= txt_sits, pos_hint={'center_x': 0.5})
      makaka = Button(size_hint=(0.8,0.1), text="Продолжить")
      makaka.on_press = self.next
      c4.add_widget(makaka)
      v1.add_widget(gnil)
      v1.add_widget(c4)
      self.add_widget(v1)

   def next(self):
      self.manager.transition.direction = 'left'
      self.manager.current = '3'

class RDScreen(Screen):
   def __init__(self,name):
      super().__init__(name = name)
      v1 = BoxLayout(orientation='vertical',size_hint=(0.5, 0.7),pos_hint={'center_x': 0.5}, spacing = 0)
      h2 = BoxLayout(orientation='horizontal', size_hint=(0.9, 0.1))
      h3 = BoxLayout(orientation='horizontal', size_hint=(0.9, 0.1))
      toba = Label(text= txt_test3, pos_hint={'center_x': 0.5})
      bor = Button(size_hint=(0.8,0.1), text="Завершить")
      bor.on_press = self.next
      piga = Label(text='Результат:')
      pigga = Label(text='Результат после отдыха:')
      self.boza = TextInput()
      self.hah = TextInput()
      v1.add_widget(toba)
      h2.add_widget(piga)
      h2.add_widget(self.boza)
      h3.add_widget(pigga)
      h3.add_widget(self.hah)
      v1.add_widget(h2)
      v1.add_widget(h3)
      v1.add_widget(bor)
      self.add_widget(v1)

   def next(self):
      global puls2, puls3
      self.manager.transition.direction = 'left'
      self.manager.current = '4'

      puls2 = self.boza.text
      puls3 = self.hah.text


class FiScreen(Screen):
   def __init__(self,name):
      super().__init__(name = name)
      v1 = BoxLayout(orientation='vertical',size_hint=(0.5, 0.7),pos_hint={'center_x': 0.5}, spacing = 0)
      self.pork = Label(text= '', pos_hint={'center_x': 0.5})
      self.john = Label(text= '', pos_hint={'center_x': 0.5})
      v1.add_widget(self.pork)
      v1.add_widget(self.john)

      self.add_widget(v1)

      self.on_enter = self.kuma

   def kuma(self):
      self.pork.text=test(puls, puls2, puls3, age)


      
class MyApp(App):
   def build(self):
      ggg = ScreenManager()
      ggg.add_widget(MainScr(name='main'))
      ggg.add_widget(STScreen(name='1'))
      ggg.add_widget(NDScreen(name='2'))
      ggg.add_widget(RDScreen(name='3'))
      ggg.add_widget(FiScreen(name='4'))
      return ggg

MyApp().run()

