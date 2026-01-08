//cote plein quand pas (mur ou vide)

function transform_mat(m){
    //m est une matrice contenant le contenu des cases 
    //la sortie est une matrice contenant quelle texture afficher
    //un mur sera ecrit avec les points cardinaux montrant ses côtés pleins
    //par exemple un mur plein en haut sera "wallT"
    //un mur plein en haut et a droite sera "wallTE"
    //l'ordre des points cardinaux est BITE (bas, izquierda, top, east)
    
    for(let i = 0; i <m.length; i++){
        for(let j = 0; j < m[i].length; j++){

            if (m[i][j] == "wall"){

                if(i-1 > 0){
                    if (m[i-1][j] != "wall" && m[i-1][j] != "void"){
                        m[i][j] = m[i][j].concat("B");
                    }
                }

                if (j-1 > 0){
                    if (m[i][j-1] != "wall" && m[i][j-1] != "void"){
                        m[i][j] = m[i][j].concat("I");
                    }
                }
                
                if(i+1 < m.length){
                    if (m[i+1][j] != "wall" && m[i+1][j] != "void"){
                        m[i][j] = m[i][j].concat("T");
                    }
                }
                
                if (j+1 < m[i].length){
                    if (m[i][j+1] != "wall" && m[i][j+1] != "void"){
                        m[i][j] = m[i][j].concat("E");
                    }
                }

            }
        }

    }
    
    return m
}
