from datetime import datetime
def pet():
   nome = input("Digite o nome do pet: ")


   data_nascimento = input("Digite a data de nascimento (dd/mm/aaaa): ")
   data_agendamento = input("Digite a data de agendamento (dd/mm/aaaa): ")
   horario_agendamento = input("Digite o horario desejado do agendamento (HH:MM): ")

   data_hora_str = data_agendamento + " " + horario_agendamento
   data_nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
   data_agendamento = datetime.strptime(data_hora_str, "%d/%m/%Y %H:%M")
   agora = datetime.now()
   if data_agendamento < agora:
       print("\n❌ Erro: Não é possível agendar para uma data/hora que já passou.")
       return

   hoje = datetime.today()
   idade = hoje.year - data_nascimento.year
   if (hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day):
       idade -= 1
   print("\n--- Dados do Agendamento ---")
   print(f"Nome do pet: {nome}")
   print(f"Data de agendamento: {data_agendamento.strftime('%d/%m/%Y')}")
   print(f"Hora da consulta: {data_agendamento.strftime('%H:%M')}")
   print(f"Idade do pet: {idade} anos")
pet()
