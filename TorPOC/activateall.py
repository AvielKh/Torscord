import subprocess
import threading
def func(id):
    subprocess.call(f"python node{id}.py", shell=True)

threading.Thread(target=func,args=(1,)).start()
threading.Thread(target=func,args=(2,)).start()
threading.Thread(target=func,args=(3,)).start()