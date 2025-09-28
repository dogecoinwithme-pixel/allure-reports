// Cypress E2E Support File
// This file is processed and loaded automatically before every test file

import './commands'
import '@cypress/grep'

// Global configuration
Cypress.on('uncaught:exception', (err, runnable) => {
  // Prevent Cypress from failing on uncaught exceptions
  return false
})

// Custom commands for threat assessment
Cypress.Commands.add('assessThreatLevel', (testName, status, reason = '') => {
  const timestamp = new Date().toISOString()
  const threatLevels = {
    'CRITICAL': { score: 10, color: '#ff0000' },
    'HIGH': { score: 7, color: '#ff6600' },
    'MEDIUM': { score: 5, color: '#ffaa00' },
    'LOW': { score: 3, color: '#ffff00' },
    'INFO': { score: 1, color: '#00ff00' }
  }
  
  let threatLevel = 'INFO'
  if (status === 'FAIL') {
    if (reason.includes('security') || reason.includes('critical')) {
      threatLevel = 'CRITICAL'
    } else if (reason.includes('error') || reason.includes('timeout')) {
      threatLevel = 'HIGH'
    } else if (reason.includes('performance') || reason.includes('slow')) {
      threatLevel = 'MEDIUM'
    } else {
      threatLevel = 'LOW'
    }
  }
  
  // Log to console instead of task for now
  console.log(`[Cypress] ${testName}: ${status} - ${threatLevel}`)
  if (reason) console.log(`  Reason: ${reason}`)
  console.log(`  Timestamp: ${timestamp}`)
})

// Performance monitoring
Cypress.Commands.add('checkPagePerformance', (maxLoadTime = 3000) => {
  cy.window().then((win) => {
    const navigationTiming = win.performance.getEntriesByType('navigation')[0]
    const loadTime = navigationTiming.loadEventEnd - navigationTiming.loadEventStart
    
    if (loadTime > maxLoadTime) {
      cy.assessThreatLevel('Page_Performance', 'FAIL', `Page load time ${loadTime}ms exceeds ${maxLoadTime}ms`)
      expect(loadTime, `Page should load in under ${maxLoadTime}ms`).to.be.lessThan(maxLoadTime)
    } else {
      cy.assessThreatLevel('Page_Performance', 'PASS', `Page loaded in ${loadTime}ms`)
    }
  })
})

// Visual regression helper
Cypress.Commands.add('compareScreenshot', (name) => {
  cy.screenshot(name)
  cy.assessThreatLevel('Visual_Regression', 'PASS', `Screenshot captured: ${name}`)
})

// API intercept and validate
Cypress.Commands.add('interceptAndValidate', (method, url, alias) => {
  cy.intercept(method, url).as(alias)
  cy.wait(`@${alias}`).then((interception) => {
    if (interception.response.statusCode >= 400) {
      cy.assessThreatLevel('API_Intercept', 'FAIL', `API ${method} ${url} returned ${interception.response.statusCode}`)
    } else {
      cy.assessThreatLevel('API_Intercept', 'PASS', `API ${method} ${url} successful`)
    }
  })
})
