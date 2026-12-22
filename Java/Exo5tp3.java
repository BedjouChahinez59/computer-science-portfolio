/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.exo5tp3;

/**
 *
 * @author csa-computer
 */
public class Exo5tp3 {

    public static void main(String[] args) {
       evaluation ev1 = new evaluation ("algo",14,12,20120);
       evaluation ev2= new evaluation("algo",9,10.5,2013);
       evaluation ev3= new evaluation ("archi",10,15,2012);
       System.out.println("    les moyennes    ");
       System.out.println("la moyenne ev1  "+ev1.moyenne());
       System.out.println("la moyenne ev2  "+ev2.moyenne());
       System.out.println("la moyenne ev3  "+ev3.moyenne() );
       System.out.println("    deliberation  ");
       System.out.println("ev1: ");
       ev1.deliberer();
       System.out.println("ev2: ");
       ev2.deliberer();
       System.out.println("ev3: ");
       ev3.deliberer();
       System.out.println("   comparaisons   ");
       System.out.println("comparaison ev1 et ev2 :");
       System.out.println(ev1.comparernote(ev2));
       System.out.println("comparaison ev2 et ev3 :");
       System.out.println(ev2.comparernote(ev3));
    }
}