import tkinter as tk
import time
import win32api
import pygetwindow as gw

TEMPO_APARICAO_RELOGIO = 10 # segundos
BG = 'gray10'

print('PARA DESLIGAR O RELOGIO, FECHAR ESTA JANELA')

def deixa_transparente(root):
    root.attributes('-alpha', 0.5)

root = tk.Tk()
w = root.winfo_screenwidth()
h = root.winfo_screenheight()
root.geometry(f'{w}x{h}')
deixa_transparente(root)
#root.attributes('-fullscreen', True) 
root.attributes('-topmost', True)
root.overrideredirect(True) # retira a barra de titulo
root.config(background=BG)

#root.wm_attributes("-transparentcolor", "gray")

# precisa baixar o DS-DIGITAL FONT
lb = tk.Label(root, font=('DS-Digital', 240),
              foreground='white',
              background=BG)


def get_idle_time():
    """Returns the system idle time in seconds."""
    return (win32api.GetTickCount() - win32api.GetLastInputInfo()) / 1000.0

def eh_video():
    VIDEO_APPS = ['youtube','netflix','vlc', 'player','mpv']
    try:
        active_window = gw.getWindowsWithTitle(gw.getActiveWindow().title)[0]
        title = active_window.title.lower()
        for app in VIDEO_APPS:
            for word in title.split(' '):
                if word in app:
                    return True
        return False
    except:
        return False

def verifica_inatividade():
    segundos_inatividade = get_idle_time()
    if segundos_inatividade > TEMPO_APARICAO_RELOGIO:
        if not eh_video():
            deixa_transparente(root)
    else:
        root.attributes('-alpha', 0)


def atualiza_relogio():
    lb.config(text=time.strftime('%H:%M:%S'))
    lb.after(1000, atualiza_relogio)
    lb.after(2000, verifica_inatividade)

lb.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
atualiza_relogio()
root.mainloop()
#if __name__ == '__main__':5
#    pass