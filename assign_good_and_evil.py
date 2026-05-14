from collections import deque

def assign_good_and_evil(graph):
    school_types = {}

    for school in graph.nodes:
        if school not in school_types:
            school_types[school] = 'good'

            queue = deque([school])

            while queue:
                current_school = queue.popleft()

                if school_types[current_school] == 'good':
                    rival_type = 'evil'
                else:
                    rival_type = 'good'

                for rival_school in graph.neighbors(current_school):

                    if rival_school not in school_types:
                        school_types[rival_school] = rival_type
                        queue.append(rival_school)

                    elif school_types[rival_school] == school_types[current_school]:
                        return None

    return school_types
