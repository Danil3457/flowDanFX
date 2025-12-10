import json
import os

# Путь к папке с нодами (tutorial_workflows)
NODES_DIRECTORY = os.path.dirname(__file__)

# Словарь для хранения данных всех нод
nodes = {}

def load_node_data():
    """Загружает все JSON файлы с нодами в словарь nodes."""
    for filename in os.listdir(NODES_DIRECTORY):
        if filename.endswith('.json'):
            node_name = filename.replace('.json', '')
            node_path = os.path.join(NODES_DIRECTORY, filename)
            
            with open(node_path, 'r', encoding='utf-8') as f:
                try:
                    nodes[node_name] = json.load(f)
                    print(f"Нода {node_name} успешно загружена.")
                except json.JSONDecodeError as e:
                    print(f"Ошибка при загрузке ноды {node_name}: {e}")

# Загрузка всех нод при инициализации
load_node_data()

# Функция для получения данных конкретной ноды
def get_node_data(node_name):
    """Возвращает данные конкретной ноды по имени."""
    return nodes.get(node_name)

# Пример использования
if __name__ == "__main__":
    # Вы можете протестировать, что данные нод загружаются корректно
    print(get_node_data("Get_Comfy_With_Comfy_Wan_Alpha"))
    print(get_node_data("automated_music_video_generator-wan_22_animate-visualfrisson"))
