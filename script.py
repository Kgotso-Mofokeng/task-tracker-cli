#task-tracker-cli
import datetime

class Task:
	# Append each new task instance
	taskDict = [] 

	def __init__(self, id, description, status, createdAt, updatedAt):
		self.id = id
		self.description = description
		self.status = status
		self.createdAt = createdAt
		self.updatedAt = updatedAt

	# Create a task
	def add(self, description, status="todo"):
		id = 0
		task = {}
		
		# Find id of task		
		for i in range(len(taskDict)):
			id = id + i
		
		



