import numpy as np
from scipy.optimize import leastsq
import matplotlib.pyplot as plt
import os

def read_info():
    with open('EOS.in', 'r') as EOS:
        EOS.readline()

        line = EOS.readline()
        tmp = line.split()
        nat = int(tmp[0])

        line = EOS.readline()
        tmp = line.split()
        etype = int(tmp[0])
        if etype == 1:  # VASP: angstrom with eV
            Vunit = 1
            Eunit = 1
        elif etype == 2:  # WIEN2k Bohr radius with Ry
            Vunit = 0.529177**3
            Eunit = 13.6057

        line = EOS.readline()
        tmp = line.split()
        vp1, vp2, nv = float(tmp[0]), float(tmp[1]), float(tmp[2])
        vfit = np.linspace(Vunit * vp1 / nat, Vunit * vp2 / nat, int(nv))

        line = EOS.readline()  # # of cases
        tmp = line.split()
        nevpt = int(tmp[0])

        v, e = [], []

        for i in range(0, nevpt):
            line = EOS.readline()
            tmp = line.split()
            v.append(Vunit * float(tmp[0]) / nat)
            e.append(Eunit * float(tmp[1]) / nat)

    return nevpt, v, e, vfit, nv


def second(V, E):  # initial guess
    a, b, c = np.polyfit(V, E, 2)

    v0 = -b / (2 * a)
    e0 = a * v0**2 + b * v0 + c
    b0 = 2 * a * v0
    bp = 4

    x0 = [e0, b0, bp, v0]

    return a, b, c, x0


def eosMB(params, vol):
    E0, B, Bp, V0 = params

    eta = (V0 / vol)**(1.0 / 3.0)

    E = E0 + (9.0 / 16.0) * B * V0 * ((eta**2 - 1.0)**3 * Bp + (eta**2 - 1.0)**2 * (6.0 - 4.0 * eta**2))

    return E


def objective(pars, y, x):
    err = y - eosMB(pars, x)
    return err


def fitting(x0, e, v, vol):
    MBparams, _ = leastsq(objective, x0, args=(e, v))

    print('E0:  %10.5f' % MBparams[0])
    print('B:   %10.5f' % MBparams[1])
    print('Bp:  %10.5f' % MBparams[2])
    print('V0:  %10.5f' % MBparams[3])

    E0, B, Bp, V0 = MBparams

    eta = (V0 / vol)**(1.0 / 3.0)

    P = (3.0 * B / 2.0) * (eta**7.0 - eta**5.0) * (1 + (3.0 / 4.0) * (Bp - 4.0) * (eta**2.0 - 1))

    P = P * 1.60218 * 10**2

    return MBparams, P


def write_result(nv, vfit, P, E, MBparams):
    nv = int(nv)

    A2B=1.88973**3

    bohr = MBparams[3] * A2B
    H = E + (P / (1.60218 * 10**2)) * vfit

    with open('EOS.dat', 'w') as RESULT:
        RESULT.write('# V0: %10.5f angstrom^3 \t' % MBparams[3])
        RESULT.write('V0: %10.5f (a.u.)^3 \n' % bohr)
        RESULT.write('# E0: %10.5f eV \n' % MBparams[0])
        RESULT.write('# B: %10.5f eV/A^3 = %10.5f Gpa \t' % (MBparams[1], MBparams[1] * 160.21773))
        RESULT.write('Bp: %10.5f \t' % MBparams[2])
        RESULT.write('\n')
        RESULT.write('#   V (angstrom^3)    P (GPa)         E (eV)         H (eV) \n')

        for i in range(0, nv):
            RESULT.write('%15.5f' % vfit[i])
            RESULT.write('%15.5f' % P[i])
            RESULT.write('%15.5f' % E[i])
            RESULT.write('%15.5f' % H[i])
            RESULT.write('\n')


if os.path.isfile("EOS.in"):
    pass
else:
    with open('EOS.in', 'w') as EOS:
        EOS.write('EOS3.py input\n')
        EOS.write('1                : natoms \n')
        EOS.write('2                : etype 1: Anstrom w/ eV 2: Bohr radius w/ Ry \n')
        EOS.write('250.0 300.0 100  : vplt1, vplt2, nvplt \n')
        EOS.write('3                : nevpt \n')
        EOS.write('275.92786       -1160.14421933\n')
        EOS.write('284.20566       -1160.14363680\n')
        EOS.write('267.65003       -1160.14307730\n')
        print("There is NO \"EOS.in\" file!!!")
        print("I will make \"EOS.in\" file for you. You need to modify it")
        exit()

nevpt, v, e, vfit, nv = read_info()

a, b, c, x0 = second(v, e)

MBparams, P = fitting(x0, e, v, vfit)

E = [eosMB(MBparams, v) for v in vfit]
write_result(nv, vfit, P, E, MBparams)

plt.plot(v, e, 'bo')
plt.plot(vfit, eosMB(MBparams, vfit), 'r--', label='Murnaghan fit')
plt.xlabel(r'Volume ($\AA^3$)')
plt.ylabel('Energy (eV)')
plt.show()
