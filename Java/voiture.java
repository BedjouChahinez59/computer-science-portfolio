package com.mycompany.exo4tp3;

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */

/**
 *
 * @author csa-computer
 */
// extends voiture herite de vehicule
public class voiture extends vehicule {
    private int nbrPortes ;// attribut privé
    public voiture (String marque,int nbrPortes){
        super(marque);// appeller le constructeur dee la classe mere
        this.nbrPortes= nbrPortes;
        
    }
    public void ouvrirCoffre(){
        System.out.println("le coffre de la voiture de marque " +marque+ " avec " +nbrPortes+ " de portes est ouvert");
        
    }
    
}
