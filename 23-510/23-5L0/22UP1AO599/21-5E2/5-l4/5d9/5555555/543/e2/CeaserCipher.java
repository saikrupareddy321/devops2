
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Scanner;
public class CeaserCipher
{
static Scanner sc=new Scanner(System.in);
static BufferedReader br=new BufferedReader(new InputStreamReader(System.in);
public static void main(String args[])throws IOException
{
System.out.print("Enter the String:");
String str=br.readLine();
System.out.println("Enter the key:");
int key=sc.nextInt();
String encrypted=encrypt(String str,int key);
System.out.println("\nEncrypted String is:"+encrypt);
String decrypted=decrypt(encrypted,int key);
System.out.println("\nDecrypted String is:"+decrypt);
System.out.println();
}
public static String encrypted(String str,int key)
{
String encrypted=" ";
for(int i=0;i<str.length();i++)
{
int c=chatAt(i);
if(Character.isUppercase(c))
{
c=c+(key%26);
if(c>'Z')
{
c=c-26;
}
else if(Character.isLowercase(c))
{
if(c>'z')
{
c=c-26;
}
Encrypted+=(char)c;
}
return encrypted;
}

public static String decrypted(String str,int key)
{
String decrypted=" ";
for(int i=0;i<str.length();i++)
{
int c=chatAt(i);
if(Character.isUppercase(c))
{
c=c-(key%26);
if(c<'Z')
{
c=c+26;
}
else if(Character.isLowercase(c))
{
if(c>'z')
{
c=c+26;
}
Decrypted+=(char)c;
}
return decrypted;
}
}






