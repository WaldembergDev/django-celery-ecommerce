# Seu_projeto/celery.py

import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_autogestao.settings')

app = Celery('ecommerce_autogestao')

# Use uma string aqui para que o worker não tenha que serializar o objeto de configuração para subprocessos.
# namespace='CELERY' significa que todas as chaves de configuração relacionadas ao celery devem ter um prefixo `CELERY_`.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Carregue os módulos de tarefa de todos os aplicativos Django registrados.
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
