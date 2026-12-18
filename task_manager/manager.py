from models import Task
from typing import Literal
import uuid

class TaskManager:
    
    def __init__(self):
        self.tasks = []
        self.task_status_options =['incomplete','in_progress','complete']
    
    # creates a Task object and appends it to tasks list
    def create_task(self,task_name: str, task_description: str, task_status : Literal['incomplete','in_progress','complete'] = 'incomplete'):
        
        try:
            if not isinstance(task_name, str) or not isinstance(task_description, str):
                raise TypeError('Task Name and Description must be Strings')
            
            if not task_name.strip() or not task_description.strip():
                raise ValueError("Task Name and Description can be empty")
            
            if task_status not in self.task_status_options:
                raise ValueError(f"Invalid status '{task_status}'. Must be one of {self.task_status_options}")
            
            task = Task(task_id = uuid.uuid4(), task_name=task_name, task_description=task_description, task_status= task_status)
            self.tasks.append(task)
            return f"Task '{task.task_name}' successfully created (ID: {task.task_id})"
        
        except Exception as e:
            return f'Task Creation Failed due to {e}'
    
    # Updates specific task status from existing tasks list 
    def update_task(self, task_id: str, task_status: str):
        try:
            task_id = task_id.strip()
            task_status = task_status.strip().lower()
            
            if task_status not in self.task_status_options:
                raise ValueError(f"Invalid status '{task_status}'. Must be one of {self.task_status_options}")
            
            for task in self.tasks:
                if task.task_id== task_id:
                    task.task_status= task_status
                    return f'Successfully updated task status to {task_status} with task id {task_id}'
                
            return f'Task Not found with the task id {task_id}'
        
        except Exception as e:
            return f'Task update Failed due to {e}'
        
                
                
    
    
    
if __name__ == '__main__':
    t= TaskManager()
    res = t.create_task('book readnig', "1", 'incomplete')
    print(t.tasks[0])
    r = t.update_task(t.tasks[0].task_id,'comjplete')
    print(r)
    print(t.tasks[0])
    