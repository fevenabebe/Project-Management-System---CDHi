from rest_framework import serializers
from .models import *
from projects.models import *
from projects.serializers import *
from api.serializer import UserSerializer


class Activity_ListSerializer(serializers.ModelSerializer):
    project_name = ProjectSerializer
    class Meta:
        model =Activity_list
        # fields = ['project_name','description','start_date','end_date']
        fields = '__all__'
 
class TaskCardSerializer(serializers.ModelSerializer):
    activity=Activity_ListSerializer
    class Meta:
        model = Task_card
   
        fields = '__all__'


from .models import Task_CheckList

class TaskCheckListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task_CheckList
        fields = '__all__'      
        
        
        
class TaskMemberSerializer(serializers.ModelSerializer):
    assigned_to_id = serializers.PrimaryKeyRelatedField(source='assigned_to', queryset=User.objects.all())
    task_id = serializers.PrimaryKeyRelatedField(source='task', queryset=Task_card.objects.all())
    assigned_to_first_name = serializers.CharField(source='assigned_to.first_name', read_only=True)
    class Meta:
        model = Task_Member
        fields = ['id', 'assigned_to_id', 'assigned_to_first_name','task_id', 'created_at', 'updated_at']
        
class TaskCardAttachmentSerializer(serializers.ModelSerializer):
  task_card = TaskCardSerializer()
  class Meta:
    model = TaskCard_Attachment
    fields = ['id', 'name', 'path', 'created_at', 'updated_at', 'task_card']
    

