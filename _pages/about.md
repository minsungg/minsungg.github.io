---
layout: about
title: Minsung Ryu
permalink: /
subtitle: Korea University · Data Science
profile:
  align: right
  image: My_Face.jpg
  image_circular: false
selected_papers: false
social: true
announcements:
  enabled: false
latest_posts:
  enabled: false
nav: false
nav_order: 1
---

### Mathematics × Machine Learning

**I am an undergraduate student in Data Science at Korea University, interested in understanding, implementing, and evaluating machine learning models.**

My experience spans theoretical analysis of deep learning under finite-precision floating-point arithmetic, fMRI representation learning, and LLM-based user review analysis. I approach machine learning by connecting mathematical foundations with practical implementation and empirical evaluation.

---

## Research Interests

<div class="mb-4">
  <h4>Machine Learning Theory</h4>
  <p>
    I am interested in how finite-precision computation affects the behavior and capabilities of machine learning models.
    While much of machine learning theory assumes real-valued computation, practical systems operate on discrete representations such as fixed-point and floating-point numbers.
    I explore the implications of these computational constraints for model expressivity and efficiency.
  </p>
</div>

---

## Selected Projects

<div class="row row-cols-1 row-cols-md-2">
  <div class="col mb-4">
    <div class="card h-100">
      <div class="card-body">
        <h5 class="card-title">fMRI Representation Learning &amp; Brain-to-Text Decoding</h5>
        <p class="card-text">
          An fMRI representation learning project connecting an HCP-trained encoder to GPT-2 for NSD image caption generation.
        </p>
        <a href="https://github.com/minsungg/fMRI-Representation-Learning-and-Brain-to-Text-Decoding" target="_blank" rel="noopener noreferrer">View repository →</a>
      </div>
    </div>
  </div>

  <div class="col mb-4">
    <div class="card h-100">
      <div class="card-body">
        <h5 class="card-title">Step Neural Network Expressivity under Floating-Point Arithmetic</h5>
        <p class="card-text">
          Theoretical analysis of the expressive power of step neural networks under finite-precision floating-point computation.
        </p>
        <a href="{{ '/projects/3_floating_point_nn/' | relative_url }}">View project →</a>
      </div>
    </div>
  </div>
</div>

<div class="text-center mt-2">
  <a href="{{ '/projects/' | relative_url }}">View all projects →</a>
</div>
