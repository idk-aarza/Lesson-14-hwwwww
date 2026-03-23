file=open('Codingal.txt', 'r')
print(file.read())
file.close()

file= open('Codingal.txt', 'r')
print("\n Read in parts \n")
print(file.read(8))
file.close()

fn=open('Codingall.txt', 'r')

fn1= open('CodingalUpdatedd.txt', 'w')

cont= fn.readlines()
type(cont)
for i in range(1, len(cont)+1):
    if (i % 2 != 0):
        fn1.write(cont[i-1])
    else:
        pass
    
fn1.close()
fn1= open('CodingalUpdatedd.txt', 'r')
cont1= fn1.read()
print(cont1)

fn.close()
fn1.close()

file1= open('Codingal.txt', 'r')
file2= open('CodingalUpdated.txt', 'w')
for line in file1.readlines():
    
    if not( line.startswith('Coding')):
        
        print(line)
        file2.write(line)

file2.close()
file1.close()