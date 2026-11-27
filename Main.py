class CanalNotificacao:
    def enviar(self, destinatario, mensagem):
        pass

class Email(CanalNotificacao):
    def enviar(self, destinatario, mensagem):
        print(f"E-mail enviado para {destinatario}: {mensagem}")

class SMS(CanalNotificacao):
    def enviar(self, destinatario, mensagem):
        print(f"SMS enviado para {destinatario}: {mensagem}")

class Push(CanalNotificacao):
    def enviar(self, destinatario, mensagem):
        print(f"Notificação Push enviada para {destinatario}: {mensagem}")

class CanalNotificacaoFactory:
    def criar_canal(self):
        pass

class EmailFactory(CanalNotificacaoFactory):
    def criar_canal(self):
        return Email()

class SMSFactory(CanalNotificacaoFactory):
    def criar_canal(self):
        return SMS()

class PushFactory(CanalNotificacaoFactory):
    def criar_canal(self):
        return Push()

print("Escolha o canal de notificação:")
print("1 - E-mail")
print("2 - SMS")
print("3 - Push")

opcao = input("Digite a opção: ")

if opcao == "1":
    fabrica = EmailFactory()
elif opcao == "2":
    fabrica = SMSFactory()
elif opcao == "3":
    fabrica = PushFactory()
else:
    print("Opção inválida.")
    exit()

destinatario = input("Digite o destinatário: ")
mensagem = input("Digite a mensagem: ")

canal = fabrica.criar_canal()
canal.enviar(destinatario, mensagem)
