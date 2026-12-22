package com.mycompany.exo4tp3;

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */

/**
 *
 * @author csa-computer
 */
public class vehicule {
     protected String marque ; // attribut protégé
     public vehicule(String marque){
         this.marque = marque;
     }
     public void demarrer(){
         System.out.println("la marque du vehicule est " +marque);
     }
}
