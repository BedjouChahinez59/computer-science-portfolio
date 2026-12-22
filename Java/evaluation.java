package com.mycompany.exo5tp3;

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */

/**
 *
 * @author csa-computer
 */
public class evaluation extends note {
    private int annevalu; // attribut accessible uniquement dans la classe evaluation
     public evaluation(String module, double notetp,double noteexam, int annevalu){
         super(module , notetp,noteexam);
         this.annevalu=annevalu;
     }
     public int getannevaluation(){
         return annevalu;// recupere l annee
     }
     public void setannevaluation(int annevalu){
         this.annevalu=annevalu;// modifie l annee
     }
     public void deliberer(){// verifie si la moy est sup ou egale a 10
         if(super.moyenne()>=10){
             System.out.println("admis");
         }else{
             System.out.println("ajourne");
         }
     }
     public String comparernote(evaluation ev){// comparer si note tp et evaluation concernent le m module
         if(this.module.equals(module)){
             if (this.notetp>ev.notetp){
                 return "la meilleure note de tp est "+ this.notetp;
             }else if (this.notetp< ev.notetp){
                 return " la meilleure note tp est "+ev.notetp;
             }else{
                 return "les deux notes sont les memes "+this.notetp;
             }
         
     }else {
             return "les 2 evaluations ne concernent pas le m module";
         }
     
    
}
}
