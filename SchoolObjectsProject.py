class School:
    def __init__(self,name,level,numberOfStudents):
        self.name=name
        self.level=level
        self.numberOfStudents=numberOfStudents
    def get_name(self):
        return self.name
    def get_level(self):
        return self.level
    def get_numberOfStudents(self):
        return self.numberOfStudents
    def set_numberOfStudents(self,new_numberOfStudents):
        self.numberOfStudents=new_numberOfStudents
    def __repr__(self):
        return "A {level} school named {name} with {numberOfStudents} students".format(name=self.name,level=self.level,numberOfStudents=self.numberOfStudents)
    
class PrimarySchool(School):
    def __init__(self, name, level, numberOfStudents,pickupPolicy):
        super().__init__(name, 'primary', numberOfStudents)
        self.pickupPolicy=pickupPolicy
    def get_pickupPolicy(self):
        return self.pickupPolicy
    def __repr__(self):
        p=super().__repr__()
        return p + "The pickup policy is {pp}".format(pp=self.pickupPolicy)


p=PrimarySchool("BestSchool","",222,"cool")
print(p.get_pickupPolicy())
print(p)

class HighSchool(School):
    def __init__(self, name, level, numberOfStudents,sportsTeams):
        super().__init__(name, "high", numberOfStudents)
        self.sportsTeams=sportsTeams
    def get_sportsTeams(self):
        return self.sportsTeams
    def __repr__(self):
        p=super().__repr__()
        return p+ "Sports team are: {sport}".format(sport=self.sportsTeams)
    
h=HighSchool("HighSchoolAlabama","",323,["team1","team2","team3"])
print(h.get_sportsTeams())
print(h)