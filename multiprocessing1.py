import time 
from multiprocessing import Process


def  message_send () :
    print("Start user send message")
    time.sleep(1)
    print("Send message finished")
    
    
def message_storage() :
    print("Start user message store telegram cloud")
    time.sleep(1)
    print("Store message finished")
    
    
def message_receive() :    
    print("Start user message receive another user")
    time.sleep(1)
    print("Message receive finished")
    
    
    
    
if __name__=="__main__" :
    
    start=time.time()
    
    
    tgm1=Process(target=message_send)
    tgm2=Process(target=message_storage)
    tgm3=Process(target=message_receive)
    
    
    tgm1.start()
    tgm2.start()
    tgm3.start()
    
    
    tgm1.join()
    tgm2.join()
    tgm3.join()
    
    
    end=time.time()
    
    print("Processing delay : ",end-start)
    
    
    
    