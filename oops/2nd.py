class Manager:
    company = 'MI'
    def __init__(slf,name):
        slf.name = name
        # slf.company = company

        print(f"the manager is in {Manager.company} and name is {slf.name}")
m = Manager('raj')
            