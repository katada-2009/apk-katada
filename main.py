from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
Window.clearcolor=(0.05,0.05,0.08,1)

class Calc(BoxLayout):
 def __init__(self,**k):
  super().__init__(orientation='vertical',padding=20,spacing=12,**k)
  self.add_widget(Label(text='My Calculator',font_size=26,bold=True,color=(1,0.6,0.1,1),size_hint_y=None,height=50))
  self.add_widget(Label())
  self.s=Label(text='0',font_size=56,bold=True,halign='right',size_hint_y=None,height=100)
  self.s.bind(size=lambda a,v:setattr(a,'text_size',v))
  self.add_widget(self.s)
  side=(Window.width-70)/4
  g=GridLayout(cols=4,spacing=10,size_hint_y=None,height=side*5+40)
  keys='C()/789*456-123+0.'.split()
  keys=['C','(',')','/','7','8','9','*','4','5','6','-','1','2','3','+','0','.','DEL','=']
  for t in keys:
   if t in '/-*+()': c=(1,0.55,0.1,1)
   elif t=='=': c=(0.1,0.8,0.35,1)
   elif t in('C','DEL'): c=(0.9,0.2,0.25,1)
   else: c=(0.16,0.16,0.22,1)
   b=Button(text=t,font_size=20 if t=='DEL' else 28,bold=True,background_normal='',background_color=c,size_hint_y=None,height=side)
   b.bind(on_press=self.press)
   g.add_widget(b)
  self.add_widget(g)
 def press(self,b):
  t,cur=b.text,self.s.text
  if cur in('0','Error'): cur=''
  if t=='C': self.s.text='0'
  elif t=='DEL': self.s.text=cur[:-1] or '0'
  elif t=='=':
   try: self.s.text=str(round(eval(cur),8))
   except: self.s.text='Error'
  else: self.s.text=cur+t

class MyApp(App):
 def build(self): return Calc()
MyApp().run()
