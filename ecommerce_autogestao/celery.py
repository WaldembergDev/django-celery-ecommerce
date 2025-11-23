# Seu_projeto/celery.py

import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_autogestao.settings')

app = Celery('ecommerce_autogestao')

# configurando celery beat
app.conf.enable_utc = False
app.conf.update(timezone = 'America/Sao_Paulo')

# namespace='CELERY' significa que todas as chaves de configuração relacionadas ao celery devem ter um prefixo `CELERY_`.
app.config_from_object('django.conf:settings', namespace='CELERY')

# configuração do agendador celery beat
app.conf.beat_schedule = {
    'tarefa-a-cada-30-minutos': {
        'task': 'loja.tasks.cancelar_pedidos_expirados',
        'schedule': crontab(minute='*/30'),
    }
}

# Carregue os módulos de tarefa de todos os aplicativos Django registrados.
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')