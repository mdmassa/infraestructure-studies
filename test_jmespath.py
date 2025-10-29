import jmespath

data = {'users': [{'name':'Ana'}, {'name':'João'}]}

result = jmespath.search('users[*]', data)

print(result)