 /*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.exo4tp3;

/**
 *
 * @author csa-computer
 */
public class Exo4tp3 {
  public static void main(String[] args){
      voiture v1= new voiture("Ferrari",2); //instancier objet voiture  
      vehicule v2=v1; //uptcasting: stocke v1 dans une var de ref v2 type vehicule
      v2.demarrer();
      
      if(v2 instanceof voiture){
          voiture v3=(voiture ) v2;//verifier si l objet appartient reelement a la classe voiture
          v3.ouvrirCoffre();
          v3.demarrer();
      }else{
          System.out.println("conversion impossible");
      }
   
  }
    
    }

