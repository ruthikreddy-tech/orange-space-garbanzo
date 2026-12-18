from typing import Literal
import uuid


class Task:
    
    def __init__(self,task_id, task_name: str,task_description: str, task_status: Literal['incomplete','in_progress','complete'] = 'incomplete'):
        self.task_id = task_id
        self.task_name = task_name
        self.task_description = task_description
        self.task_status = task_status
    
    def __str__(self):
        return f"ID: {self.task_id}, TASK_NAME: {self.task_name}, TASK_DESCRIPTION: {self.task_description}, TASK_STATUS: {self.task_status}"
   
        

if __name__ == "__main__":
    t = Task('book reading','read books')
    print(t)