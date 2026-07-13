// ======================================================
// AI Skill Gap Detection & Career Development System
// Main JavaScript File
// ======================================================

// ----------------------------
// Hugging Face Backend URL
// ----------------------------

const API_URL = "https://padhmasri-app.hf.space/gradio_api/call/predict";


// ======================================================
// Save User Details
// ======================================================

function saveUserData() {

    const userData = {

        name: document.getElementById("name")?.value || "",

        goal: document.getElementById("goal")?.value || "",

        skills: document.getElementById("skills")?.value || "",

        skillLevels: document.getElementById("levels")?.value || "",

        confidence: document.getElementById("confidence")?.value || "",

        consistency: document.getElementById("consistency")?.value || "",

        adaptability: document.getElementById("adaptability")?.value || "",

        traits: document.getElementById("traits")?.value || ""

    };

    localStorage.setItem("userData", JSON.stringify(userData));

    console.log("User Data Saved");

}


// ======================================================
// Get User Details
// ======================================================

function getUserData() {

    return JSON.parse(localStorage.getItem("userData"));

}


// ======================================================
// Save AI Report
// ======================================================

function saveAIReport(report) {

    localStorage.setItem("aiReport", report);

}


// ======================================================
// Get AI Report
// ======================================================

function getAIReport() {

    return localStorage.getItem("aiReport");

}


// ======================================================
// Loading Screen
// ======================================================

function showLoading() {

    window.location.href = "fifth.html";

}


// ======================================================
// Progress Screen
// ======================================================

function showProgress() {

    window.location.href = "sixth.html";

}


// ======================================================
// Roadmap Screen
// ======================================================

function showRoadmap() {

    window.location.href = "seventh.html";

}


// ======================================================
// Profile Screen
// ======================================================

function showProfile() {

    window.location.href = "eight.html";

}