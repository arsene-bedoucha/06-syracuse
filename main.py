"""Ce module affiche la courbe de la suite de Syracuse et ses arguments principaux"""

#### Fonctions secondaires ###


### imports du module pour tracer la courbe ###
from plotly.graph_objects import Scatter, Figure

### NE PAS MODIFIER ###
def syr_plot(lsyr):
    """Permet de tracer la courbe"""

    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                'xaxis': {'title': {'text':"x"}},
                                'yaxis': {'title': {'text':"y"}},
                                }
                }
    )

    x = [ i for i in range(len(lsyr)) ]
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')
    return None
#######################

def syracuse_l(n):
    """Retourne la suite de Syracuse de source n"""

    l = [ ]
    l.append(n)
    while n != 1 :
        if n%2 == 0 :
            n = n/2
            l.append(n)
        else :
            n = (n*3)+1
            l.append(n)
    return l

def temps_de_vol(l):
    """Retourne le temps de vol d'une suite de Syracuse"""

    n = 0
    for elem in l :
        n = n+1
    n = n-1
    return n

def temps_de_vol_en_altitude(l):
    """Retourne le temps de vol en altitude d'une suite de Syracuse"""

    n = 0
    u0 = l[0]
    while l[n]>=u0:
        n = n+1
    n = n-1
    return n


def altitude_maximale(l):
    """Retourne l'altitude maximale d'une suite de Syracuse"""
    return max(l)


#### Fonction principale ###


def main():
    """Fonction principale qui appelle les secondaires"""

    n = int(input('Choisir un nombre'))
    lsyr = syracuse_l(n)
    syr_plot(lsyr)
    print('Temps de vol :', temps_de_vol(lsyr))
    print('Temps de vol en altitude :', temps_de_vol_en_altitude(lsyr))
    print('Altitude maximale :', altitude_maximale(lsyr))


if __name__ == "__main__":
    main()
