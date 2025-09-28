// Custom Cypress Commands for Enhanced Testing

// Security header validation
Cypress.Commands.add('validateSecurityHeaders', (url) => {
  cy.request(url).then((response) => {
    const headers = response.headers
    const securityHeaders = [
      'x-frame-options',
      'x-content-type-options',
      'x-xss-protection',
      'strict-transport-security'
    ]
    
    let missingHeaders = []
    securityHeaders.forEach(header => {
      if (!headers[header]) {
        missingHeaders.push(header)
      }
    })
    
    if (missingHeaders.length > 0) {
      cy.assessThreatLevel('Security_Headers', 'FAIL', `Missing headers: ${missingHeaders.join(', ')}`)
    } else {
      cy.assessThreatLevel('Security_Headers', 'PASS', 'All security headers present')
    }
  })
})

// Cross-browser compatibility check
Cypress.Commands.add('checkCrossBrowserFeatures', () => {
  cy.window().then((win) => {
    const features = {
      localStorage: !!win.localStorage,
      sessionStorage: !!win.sessionStorage,
      webGL: !!win.WebGLRenderingContext,
      geolocation: !!win.navigator.geolocation,
      webRTC: !!(win.RTCPeerConnection || win.webkitRTCPeerConnection || win.mozRTCPeerConnection)
    }
    
    const unsupportedFeatures = Object.keys(features).filter(key => !features[key])
    
    if (unsupportedFeatures.length > 0) {
      cy.assessThreatLevel('Browser_Compatibility', 'MEDIUM', `Unsupported features: ${unsupportedFeatures.join(', ')}`)
    } else {
      cy.assessThreatLevel('Browser_Compatibility', 'PASS', 'All modern features supported')
    }
  })
})

// Accessibility validation
Cypress.Commands.add('checkAccessibility', () => {
  cy.get('body').then(($body) => {
    const issues = []
    
    // Check for alt text on images
    const imagesWithoutAlt = $body.find('img:not([alt])')
    if (imagesWithoutAlt.length > 0) {
      issues.push(`${imagesWithoutAlt.length} images without alt text`)
    }
    
    // Check for form labels
    const inputsWithoutLabels = $body.find('input:not([aria-label]):not([aria-labelledby])').filter((i, el) => {
      return !$body.find(`label[for="${el.id}"]`).length
    })
    if (inputsWithoutLabels.length > 0) {
      issues.push(`${inputsWithoutLabels.length} inputs without labels`)
    }
    
    // Check for heading hierarchy
    const headings = $body.find('h1, h2, h3, h4, h5, h6').toArray()
    let prevLevel = 0
    for (let heading of headings) {
      const currentLevel = parseInt(heading.tagName.charAt(1))
      if (currentLevel > prevLevel + 1) {
        issues.push('Heading hierarchy violation')
        break
      }
      prevLevel = currentLevel
    }
    
    if (issues.length > 0) {
      cy.assessThreatLevel('Accessibility', 'MEDIUM', `Accessibility issues: ${issues.join(', ')}`)
    } else {
      cy.assessThreatLevel('Accessibility', 'PASS', 'No accessibility issues found')
    }
  })
})

// Mobile responsiveness check
Cypress.Commands.add('checkMobileResponsiveness', () => {
  const viewports = [
    { name: 'Mobile', width: 375, height: 667 },
    { name: 'Tablet', width: 768, height: 1024 },
    { name: 'Desktop', width: 1920, height: 1080 }
  ]
  
  viewports.forEach(viewport => {
    cy.viewport(viewport.width, viewport.height)
    cy.wait(500) // Allow time for responsive changes
    
    // Check for horizontal scrollbars
    cy.window().then((win) => {
      if (win.document.body.scrollWidth > win.innerWidth) {
        cy.assessThreatLevel('Mobile_Responsiveness', 'MEDIUM', `Horizontal scroll on ${viewport.name}`)
      } else {
        cy.assessThreatLevel('Mobile_Responsiveness', 'PASS', `${viewport.name} viewport responsive`)
      }
    })
  })
})
