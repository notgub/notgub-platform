/*
  Warnings:

  - Added the required column `note` to the `User` table without a default value. This is not possible if the table is not empty.

*/
-- AlterTable
ALTER TABLE "public"."User" ADD COLUMN     "note" TEXT NOT NULL;
