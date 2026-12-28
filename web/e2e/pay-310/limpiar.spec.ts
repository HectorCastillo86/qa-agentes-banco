import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

test.describe('PAY-310 botón limpiar el simulador', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('PAY-310 limpiar borra el resultado @smoke', async ({ page }) => {
    await page.getByLabel('Monto en pesos').fill('120000');
    await page.getByLabel('Número de cuotas').fill('3');
    await page.getByRole('button', { name: 'Calcular' }).click();
    await expect(page.getByRole('status')).toHaveText('Total: $120.000 en 3 cuotas de $40.000');

    await page.getByRole('button', { name: 'Limpiar' }).click();
    await expect(page.getByLabel('Monto en pesos')).toHaveValue('');
    await expect(page.getByLabel('Número de cuotas')).toHaveValue('');
    await expect(page.getByRole('status')).toBeEmpty();
  });

  test('PAY-310 después de limpiar se puede simular de nuevo', async ({ page }) => {
    await page.getByLabel('Monto en pesos').fill('120000');
    await page.getByLabel('Número de cuotas').fill('3');
    await page.getByRole('button', { name: 'Calcular' }).click();
    await page.getByRole('button', { name: 'Limpiar' }).click();

    await page.getByLabel('Monto en pesos').fill('120000');
    await page.getByLabel('Número de cuotas').fill('4');
    await page.getByRole('button', { name: 'Calcular' }).click();
    await expect(page.getByRole('status')).toHaveText('Total: $127.200 en 4 cuotas de $31.800');
  });

  test('PAY-310 la página tras limpiar cumple WCAG A y AA', async ({ page }) => {
    await page.getByLabel('Monto en pesos').fill('120000');
    await page.getByLabel('Número de cuotas').fill('3');
    await page.getByRole('button', { name: 'Calcular' }).click();
    await page.getByRole('button', { name: 'Limpiar' }).click();

    const resultado = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
    expect(resultado.violations).toEqual([]);
  });
});
