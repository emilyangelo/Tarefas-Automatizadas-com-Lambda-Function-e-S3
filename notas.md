# Notas e Aprendizados — AWS Lambda + S3 Automation

## 🧠 Conceitos Fundamentais

O **AWS Lambda** é um serviço de computação *serverless* que permite executar código sem precisar provisionar ou gerenciar servidores. Ele é ideal para tarefas event-driven (baseadas em eventos), reagindo automaticamente a ações em outros serviços da AWS, como uploads no Amazon S3.

O **Amazon S3 (Simple Storage Service)** é um serviço de armazenamento de objetos altamente escalável e durável. Ele é usado para armazenar e recuperar qualquer quantidade de dados a qualquer momento, sendo amplamente utilizado para backup, hospedagem de conteúdo estático e integração com outras soluções AWS.

A combinação entre **Lambda e S3** permite criar fluxos automatizados: sempre que um arquivo é enviado (ou removido) de um bucket, uma função Lambda pode ser acionada para processar esse evento — por exemplo, converter formatos, gerar logs, ou mover arquivos entre pastas.

---

## ⚙️ Funcionamento do Fluxo Lambda + S3

1. **Evento S3 → Lambda:**  
   O bucket S3 é configurado para disparar um evento sempre que um arquivo é adicionado. Esse evento contém informações sobre o objeto, como nome e localização.

2. **Execução Lambda:**  
   A função Lambda recebe os dados do evento e executa o código configurado (em Python, Node.js, etc).  
   Exemplo de uso comum:
   - Processar imagens (redimensionar, converter, etc);
   - Ler e validar dados de um CSV;
   - Enviar notificações via SNS;
   - Gravar logs no CloudWatch.

3. **Monitoramento com CloudWatch:**  
   O **AWS CloudWatch Logs** armazena e exibe os resultados das execuções da Lambda, facilitando a análise de erros e desempenho.

---

## 🚀 Boas Práticas de Automação

- **Mantenha funções pequenas e específicas:**  
  Cada Lambda deve realizar uma tarefa única e bem definida.

- **Use variáveis de ambiente:**  
  Elas permitem alterar configurações sem modificar o código-fonte.

- **Implemente tratamento de erros:**  
  Utilize blocos `try/except` (em Python, por exemplo) para evitar falhas não tratadas.

- **Evite dependências pesadas:**  
  Pacotes grandes aumentam o tempo de inicialização e o custo de execução.

- **Controle de versão e logs:**  
  Acompanhe alterações no código via GitHub e monitore execuções no CloudWatch.

---

## 💡 Conclusão

Automatizar tarefas com **AWS Lambda e S3** é uma forma prática e eficiente de eliminar processos manuais e garantir maior consistência nas aplicações.  
Essas integrações refletem o conceito de **infraestrutura como código** e o paradigma *event-driven*, fortalecendo a escalabilidade, resiliência e agilidade em ambientes na nuvem.

Esse aprendizado demonstra como diferentes serviços AWS podem ser orquestrados de forma simples, modular e sem a necessidade de servidores dedicados — um dos pilares da computação *serverless* moderna.
