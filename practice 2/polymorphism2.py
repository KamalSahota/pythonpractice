class Notifier:
    def __init__(self):
        pass

    def notify(self):
        pass

class EmailNotifier(Notifier):
    def __init__(self):
        super().__init__()
    
    def notify(self,message):
        print(f"Sending Email: {message}")

class SMSNotifier(Notifier):
    def __init__(self):
        super().__init__()

    def notify(self,message):
        print(f"Sending message: {message}")

class PushNotifier(Notifier):
    def __init__(self):
        super().__init__()
    
    def notify(self,message):
        print(f"Sending Push Notification: {message}")
              
def send_all(notifier_list,message):
    for notification in notifier_list:
        notification.notify(message)


message="Sending security notification to Kamal"
notifiers=(EmailNotifier(),SMSNotifier(),PushNotifier())
send_all(notifiers,message)

