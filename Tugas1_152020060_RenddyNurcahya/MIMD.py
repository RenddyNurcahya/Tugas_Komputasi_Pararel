from multiprocessing import Process

def algorithm_A(data):
    print("A:", data * 2)

def algorithm_B(data):
    print("B:", data + 5)

def algorithm_C(data):
    print("C:", data ** 2)

def algorithm_D(data):
    print("D:", data - 3)


if __name__ == "__main__":
    p1 = Process(target=algorithm_A, args=(5,))
    p2 = Process(target=algorithm_B, args=(10,))
    p3 = Process(target=algorithm_C, args=(3,))
    p4 = Process(target=algorithm_D, args=(20,))

    p1.start()
    p2.start()
    p3.start()
    p4.start()

    p1.join()
    p2.join()
    p3.join()
    p4.join()

    print("MIMD selesai")