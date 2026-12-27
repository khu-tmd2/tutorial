from numpy import *
import fnmatch
import sys

def case():
   case = input("Enter the input structure file name: ")

   if fnmatch.fnmatch(case, '*.scf.in'):
      prgm = 'QE'
      print('You have a QE structure file\n')
   elif fnmatch.fnmatch(case, 'POSCAR'):
      prgm = 'VASP'
      print('You have a VASP structure file')
   elif fnmatch.fnmatch(case, '*.struct'):
      prgm = 'W2k'
#      print('You have a WIEN2k structure file')
      sys.exit("WIEN2k case.struct format is not supported yet")
   else:
      sys.exit("Please check your structure file!!!\nI can only handle QE (case.scf.in) & VASP (POSCAR) & WIEN2k (case.struct)")


   volume = input("NUMBER OF VOLUME CHANGES? ")
   num = int(volume)

   vol =[]
   for i in range(1, num+1):
      tmp =input("Please enter value {} (in %): ".format(i))
      vol.append(float(tmp))

   return case, prgm, num, vol

def QE(case, num, vol):

   struct = open(case, 'r')

   tmp=case.split('.')
   print(tmp[0])

   for i in vol:
      latt = ((100.0 + i)/100.0)**(1.0/3.0)
      with open('{}_{}.scf.in'.format(tmp[0], i), 'w') as output:

         struct.seek(0)
         for line in struct:
            output.write(line)
            if 'CELL_PARAMETERS' in line: break
         for k in range(0,3):
            dd = struct.readline().split()
            dd0 = latt*float(dd[0])
            dd1 = latt*float(dd[1])
            dd2 = latt*float(dd[2])
            output.write('\t{0:>12.10f}\t{1:>12.10f}\t{2:12.10f}\n'.format(dd0, dd1, dd2))
         while not line:
            tmp=struct.readline()
            output.write(tmp)

def VASP(case, num, vol):

   struct = open(case, 'r')

   for i in vol:
      latt = ((100.0 + i)/100.0)**(1.0/3.0)
      with open('{}_vol_{}'.format(case, i), 'w') as output:

         struct.seek(0)
         line=struct.readline()
         output.write(line)

         tmp=struct.readline()
         factor = float(tmp)*latt
         output.write('{}\n'.format(factor))

         while True:
            line=struct.readline()
            if not line: break
            output.write(line)

def W2k(case, num, vol):
   sys.exit("WIEN2k case.struct format is not supported yet")

case, prgm, num, vol = case()


if prgm == 'QE':
   QE(case, num, vol)
elif prgm == 'VASP':
   VASP(case, num, vol)
elif prgm == 'W2k':
   W2k(case, num, vol)