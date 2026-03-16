import matplotlib.pyplot as plt
def vykres_kruznic(circle_1, circle_2):
    r1 = circle_1["r"]
    r2 = circle_2["r"]
    x1 = circle_1['x']
    x2 = circle_2['x']
    y1 = circle_1['y']
    y2 = circle_2['y']

    fig, ax = plt.subplots()  # připravení okna pro vykreslení
    ax.autoscale()
    ax.set_xlim(-5, 10)
    ax.set_ylim(-5, 10)

    circle = plt.Circle((x1,y1), r1, fill=False, color="blue")  # vytvoření kružnice

    ax.add_patch(circle)  # přidání kružnice do okna

    circle = plt.Circle((x2,y2), r2, fill=False, color="red")  # vytvoření kružnice

    ax.add_patch(circle)  # přidání kružnice do okna

    ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
    plt.show()  # zobrazení okna s kružnicí