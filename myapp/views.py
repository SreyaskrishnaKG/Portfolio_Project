from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse

class AboutView(View):
    def get(self,request):
        data={
            "ID":1,
            "full_name":"sreyas",
            "title":"Python django full stack intern",
            "bio":"A passionate develepor who is always willing to bulid real world applications",
            "DOB":"03/02/2005",
            "email":"sreyas627@gmail.com",
            "contact":"4567567856",
            "location":"kakkanadu",    
            "github_url": "https://github.com/adi-kesav",
            "linkedin_url": "https://linkedin.com/in/adi-kesav"
        }
        
        return JsonResponse(data)

class EducationView(View):
    def get(self,request):
        info={
            'ID':1,
            'INSTITUTION':"luminar",
            'DEGREE':'BCA',
            'UNIVERSITY':'MG university',
            'LOCATION':'Kochi',
            'Startin year':"2023",
            'Ending year':'2026',
            "cgpa": "7.5",
            "description": "Completed Python Full Stack Development."
            
        }
        
        return JsonResponse(info)
 
   
class ProjectsViews(View):
    def get(self,request):
        # list1=[]
        projects=[
            {
            'ID':101,
            'Project title':'calculator',
            'short_description':'ai powered food recognition application',
            'long_description': 'An application that analyzes food images',
            'Technologies':['python','Mysql','Django','react'],
            "live_url": "https://dietlense.example.com",
            "github_url": "https://github.com/username/dietlense",
            "image_url": "https://example.com/d"
            # for i in Technologies:
            #     print(i,end=" ")
                        
        },
            {
            "ID":102,
            "title": "Interview Prep Blog",
            "short_description": "Educational application for programming interviews.",
            "long_description": "A platform for practicing technical interview questions",
            "Technologies":['python','Mysql','Django','react'],
            "live_url": "https://prep.example.com",
            "github_url": "https://github.com/username/interview-prep",
            "image_url": "https://example.com/interview.jpg",
            }
        ]
        
        return JsonResponse(projects,safe=False)
    
    
class SkillsViews(View):
    def get(self,request):
        skills=[
            {
            "id": 1,
            "skill_name": "Python",
            "category": "Programming Language",
            "proficiency": "Advanced",
            "years_of_experience": 4
            },
            {
            "id": 2,
            "skill_name": "Django",
            "category": "Backend",
            "proficiency": "Advanced",
            "years_of_experience": 3
            },
            {
            "id": 3,
            "skill_name": "React",
            "category": "Frontend",
            "proficiency": "Intermediate",
            "years_of_experience": 2
            }
        ]
        
        return JsonResponse(skills,safe= False)



