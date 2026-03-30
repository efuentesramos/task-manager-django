from .models import Task


def create_task(owner, validated_data):
    """
    Crea una tarea aplicando reglas de negocio.
    """
    task = Task.objects.create(owner=owner, **validated_data)

    # Ejemplo de lógica de negocio
    if "urgente" in task.title.lower():
        print("⚠️ Tarea urgente creada")

    return task