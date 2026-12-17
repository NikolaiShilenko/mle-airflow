from airflow.providers.telegram.hooks.telegram import TelegramHook

TOKEN = "8571885889:AAFE1qUv09s2S0jxAZUr44utPPGbuuhXvyk"
CHAT_ID = "-5598860695"


def send_telegram_success_message(context):
    hook = TelegramHook(token=TOKEN, chat_id=CHAT_ID)
    dag_id = context["dag"].dag_id
    run_id = context["run_id"]
    message = f"Исполнение DAG {dag_id} с id={run_id} прошло успешно!"
    hook.send_message({"chat_id": CHAT_ID, "text": message})


def send_telegram_failure_message(context):
    hook = TelegramHook(token=TOKEN, chat_id=CHAT_ID)
    run_id = context["run_id"]
    task_instance_key_str = context["task_instance_key_str"]
    message = (
        f"Исполнение DAG завершилось с ошибкой. "
        f"run_id={run_id}, task_instance_key_str={task_instance_key_str}"
    )
    hook.send_message({"chat_id": CHAT_ID, "text": message})